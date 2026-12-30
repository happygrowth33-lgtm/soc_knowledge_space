#include "Vframe_check.h"
#include <fstream>
#include <iostream>
#include <string>
int main(int argc, char **argv) {
    Verilated::commandArgs(argc,argv);
    Vframe_check top;
    auto cycle=[&](){
        top.clk=0; top.eval();
        top.clk=1; top.eval();
        top.clk=0; top.eval();
    };
    for(int i=0;i<130;i++) top.frame[i]=0;
    top.frame[4124/32]=1U<<(4124%32); // rx_open, bit 4124
    for(int i=0;i<5;i++) cycle();
    std::ifstream input("frames.hex");
    std::string line;
    int n=0;
    while(input>>line){
        if(line.size()!=1033 || n>=4096) return 3;
        for(int i=0;i<130;i++) {
            auto end=line.size()-8*i;
            auto start=end>8?end-8:0;
            top.frame[i]=std::stoul(line.substr(start,end-start),nullptr,16);
        }
        cycle();
        if(!top.match) {
            std::cerr<<"Mismatch at cycle "<<n<<"\n";return 1;
        }
        n++;
    }
    top.final();
    if(n!=4096) return 2;
    std::cout<<"GATE_RX_PASS cycles=4096 pins=2075\n";
}
