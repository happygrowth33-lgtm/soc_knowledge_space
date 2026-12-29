// Linux GPIO v1. Compare the hardware result and exact cycle count for all seeds.
#include <fcntl.h>
#include <linux/gpio.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ioctl.h>
#include <unistd.h>

static void check(int rc, const char *name)
{
    if (rc < 0) { perror(name); exit(1); }
}
static int lines(int chip, unsigned base, unsigned flags)
{
    struct gpiohandle_request req = { .flags = flags, .lines = 32,
                                      .consumer_label = "kv260-hbf-directory" };
    for (unsigned i=0; i<32; ++i) req.lineoffsets[i]=base+i;
    if (!base) req.default_values[17]=1;
    check(ioctl(chip,GPIO_GET_LINEHANDLE_IOCTL,&req),"claim");
    return req.fd;
}
static void drive(int fd, uint32_t word)
{
    struct gpiohandle_data d = {0};
    for (unsigned i=0; i<32; ++i) d.values[i]=(word>>i)&1u;
    check(ioctl(fd,GPIOHANDLE_SET_LINE_VALUES_IOCTL,&d),"write");
}
static uint32_t sample(int fd)
{
    struct gpiohandle_data d;
    uint32_t result=0;
    check(ioctl(fd,GPIOHANDLE_GET_LINE_VALUES_IOCTL,&d),"read");
    for (unsigned i=0; i<32; ++i) result |= (uint32_t)d.values[i]<<i;
    return result;
}
int main(int argc, char **argv)
{
    if (argc!=2) return 2;
    int chip=open(argv[1],O_RDONLY|O_CLOEXEC);
    check(chip,"gpio");
    struct gpiochip_info info;
    check(ioctl(chip,GPIO_GET_CHIPINFO_IOCTL,&info),"identify");
    if (info.lines!=64) return 2;
    int out=lines(chip,0,GPIOHANDLE_REQUEST_OUTPUT);
    int in=lines(chip,32,GPIOHANDLE_REQUEST_INPUT);
    FILE *expected=fopen("vectors.txt","r");
    if (!expected) { perror("vectors.txt"); return 1; }
    unsigned total=0, seed=0, word=0;
    for (unsigned i=0; i<512; ++i) {
        if (fscanf(expected,"%x %x",&seed,&word)!=2 || seed!=((0x15a3+i*0x9e37)&0xffffu)
            || (word>>15)!=0x10040 || (word&0x7fff)==0) return 1;
        drive(out,0x20000u|seed);
        usleep(10);
        if (sample(in)!=0) { fputs("reset failed\n",stderr); return 1; }
        drive(out,seed);
        uint32_t got=0;
        for (int j=0; j<100 && !(got>>31); ++j) {
            usleep(10);
            got=sample(in);
        }
        if (got!=word) {
            fprintf(stderr,"FAIL seed=%04x expected=%08x got=%08x\n",seed,word,got);
            return 1;
        }
        printf("DIR_CASE seed=%04x status=%08x\n",seed,got);
        total+=got&0x7fff;
    }
    drive(out,0x20000u);
    printf("BOARD_PASS seeds=512 completions=32768 cycles=%u\n",total);
    fclose(expected);
    close(in);
    close(out);
    close(chip);
    return 0;
}
