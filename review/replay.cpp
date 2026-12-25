#include <initializer_list>
// Host only. Separate abstract OEM counter, no physical units or GPIO.
#include "../firmware/lab/engine.h"
#include <cassert>
#include <cstdio>
using namespace lab;
const Recipe recipe{{{150,40},{600,80},{300,50}}};
int main(){
  // Reproduce rearming after one bad authorization sample.
  Engine e;
  Input off{true,false,false,false}, on{true,true,true,true};
  e.tick(0,off,recipe); e.tick(20,on,recipe); e.tick(40,on,recipe);
  e.tick(60,{true,false,true,true},recipe); e.tick(80,on,recipe);
  assert(e.state==Profile && e.elapsed==1);
  // A 23 ms delay faults even if factory signals are unchanged.
  e.tick(103,on,recipe); assert(e.state==Fault);
  puts("P3.1 reproduced false restart and timing fault");
  // Target 69000 synthetic units. One accepted request adds gain units.
  // Reference switches at 6000, 54000. Perfect counter is an optimistic bound.
  puts("gain,policy,taper_start_s,end_s,units,reason");
  for(int gain:{80,100,140}) for(int policy=0;policy<3;policy++){
    Engine f; f.tick(0,off,recipe);
    int units=0,carry=0,taper=-1,t=0;
    for(;t<1500 && units<69000;t++){
      if(policy==0 && t==1050) break;
      int stage=policy==2?(units<6000?0:units<54000?1:2):(t<150?0:t<750?1:2);
      if(stage==2 && taper<0)taper=t;
      carry+=recipe.step[stage].percent;
      bool pass=carry>=100;
      if(pass)carry-=100;
      if(policy==0){bool actual=f.tick((t+1)*20,on,recipe);assert(pass==actual);}
      if(pass)units+=gain;
    }
    printf("%d,%s,%.2f,%.2f,%d,%s\n",gain,policy==0?"fixed":policy==1?"hold":"counter",
      taper<0?-1:taper/50.,t/50.,units,units>=69000?"OEM":t==1500?"limit":"recipe");
  }
}
