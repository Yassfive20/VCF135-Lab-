#include <initializer_list>
#include "../firmware/lab/engine.h"
#include <cassert>
#include <cstdio>
using namespace lab;
int main(){
  Input off{true,false,false,false}, run{true,true,true,true};
  Recipe r{{{100,100},{150,0},{100,30}}};
  for(unsigned d=0;d<=100;d++){
    Engine e; r.step[0].percent=d;
    assert(!e.tick(0,run,r));
    assert(!e.tick(20,off,r));
    Recipe next=r;
    for(unsigned i=0;i<350;i++){
      bool pass=e.tick(40+i*20,run,next);
      next.step[0].percent=100-d;
      if(i<100)assert(e.issued==(i+1)*d/100);
      else if(i<250) assert(!pass);
    }
    assert(e.issued==d+30);
    assert(!e.tick(7040,run,r) && e.state==End);
    assert(!e.tick(7060,run,r));
  }
  Engine e;
  auto arm=[&](){assert(!e.tick(0,off,r));assert(e.tick(20,run,r));};
  arm();assert(!e.tick(40,off,r));arm();
  assert(!e.tick(60,run,r) && e.state==Fault);
  assert(!e.tick(80,run,r));arm();e.missingClock();assert(!e.tick(40,run,r));
  for(Input bad: {Input{false,true,true,true}, Input{true,true,false,true},Input{true,true,true,false}}){
    arm(); assert(!e.tick(40,bad,r) && e.state==Fault);
  }
  e.tick(0,off,r);
  assert(!e.tick(0xfffffff8u,{true,true,true,false},r)&&e.state==Factory);
  assert(e.tick(12,run,r));
  assert(!e.tick(13,run,r));
  e.tick(0,off,r);r.step[2].percent=101;assert(!e.tick(20,run,r));
  r.step[2]={0,10};assert(!r.valid());r.step[2]={3000,10};assert(!r.valid());
  assert(!plausible(false,900)&&!plausible(true,0)&&!plausible(true,2500)&&plausible(true,900));
  puts("PASS 101 densities, immutable recipe, zero, termination, interlocks, timing, rollover, bounds, ADC");
}
