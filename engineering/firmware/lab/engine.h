#pragma once
#include <stdint.h>
namespace lab {
struct Stage { unsigned cycles, percent; };
struct Recipe {
  Stage step[3];
  bool valid() const {
    unsigned total=0;
    for(auto s:step){
      if(!s.cycles || s.cycles>3000 || s.percent>100) return false;
      total+=s.cycles;
    }
    return total<=3000;
  }
};
struct Input {
  bool healthy, authorized, brew, handover;
};
enum State { Locked, Idle, Factory, Profile, End, Fault };
struct Engine {
  State state=Locked;
  unsigned elapsed=0, issued=0, duty=0;
private:
  Recipe active{};
  unsigned carry=0, stage=0, used=0, factoryTicks=0;
  uint32_t last=0;
public:
  // One event per qualified full cycle. Result is a request, never proof of current.
  bool tick(uint32_t ms, Input in, const Recipe& pending){
    duty=0;
    if(!in.healthy) { state=Fault; return false; }
    if(!in.authorized){ state=Idle; return false; }
    if(state==Locked || state==End || state==Fault) return false;
    if(!in.brew){state=Fault;return false;}
    if(state==Idle){
      if(!pending.valid()){ state=Fault; return false; }
      active=pending;
      carry=stage=used=elapsed=issued=factoryTicks=0;
      state=Factory;
    } else if(ms-last<18 || ms-last>22){
      state=Fault;return false;
    }
    last=ms;
    if(state==Factory && !in.handover){
      // Simulator limit, no real factory recognition or bypass output
      if(++factoryTicks>500)state=Fault;
      return false;
    }
    if(!in.handover){state=Fault;return false;}
    if(stage==3){state=End;return false;}
    state=Profile;
    const auto s=active.step[stage];
    duty=s.percent;
    ++elapsed;
    carry+=duty;
    bool request=carry>=100;
    if(request){carry-=100;++issued;}
    if(++used==s.cycles){++stage;used=0;}
    return request;
  }
  void missingClock(){state=Fault;duty=0;}
};
// Millivolts after 12k/10k divider. Hypothetical 0.5–4.5 V test source.
// Plausibility only; neither calibrated pressure nor sensor detection.
inline bool plausible(bool fitted,int mv){return fitted && mv>=200 && mv<=2100;}
}
