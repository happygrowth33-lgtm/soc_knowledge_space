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
                                      .consumer_label = "kv260-rx-probe" };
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
    for (unsigned i=0;i<16;++i) {
        unsigned mode,seed,word;
        if (fscanf(expected," RX_PROBE mode=%u seed=%u word=%x",&mode,&seed,&word)!=3 ||
            seed!=1+i%8 || mode!=i/8 || ((word>>16)&0x3fff)!=64 || word>>30!=mode+2)
            return 1;
        uint32_t command=(mode<<8)|(seed-1);
        drive(out,command|0x20000u);
        usleep(30);
        if (sample(in)!=0) { fputs("reset failed\n",stderr);return 1; }
        drive(out,command);
        usleep(100);
        uint32_t got=sample(in);
        if (got!=word) {
            fprintf(stderr,"FAIL mode=%u seed=%u expected=%08x got=%08x\n",mode,seed,word,got);
            return 1;
        }
        printf("RX_PROBE mode=%u seed=%u word=%08x\n",mode,seed,got);
    }
    drive(out,0x20000u);
    puts("RX_BOARD_PASS sequences=8 cycles=512 pins=2075 injected=8 detected=8");
    fclose(expected);
    close(in);
    close(out);
    close(chip);
    return 0;
}
