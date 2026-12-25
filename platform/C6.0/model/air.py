#!/usr/bin/env python3
"""C6.0 part 3: can the machine find air in its own cylinder, and how long does the first fill take? Run: python3 air.py --check"""
import json, math, sys
from pathlib import Path
A = math.pi*22**2; ENC = .02                                             # piston area mm2 ; smallest volume step the encoder sees, ml (C5.0)
def travel(air_ml, bar): return air_ml*(1-1/(1+bar))*1e3/A                # mm the piston moves to squeeze air at room pressure to `bar`, slow, constant temperature
water = 4.6e-10*3e5*(114+95+7)                                            # ml the water itself gives at 3 bar
R = {"at_3_bar": {f"{a} ml air": {"piston_mm": travel(a, 3), "ml": a*.75, "encoder_steps": a*.75/ENC} for a in (.1, .3, 1., 5.)}, "water_gives_ml_at_3_bar": water,
     "delay_s_from_1_ml_at_6_bar_and_1.6_ml_s": (1-1/7)/1.6,
     "first_fill": {"to_fill_ml": 9+95+7+20, "strokes": math.ceil((9+95+7+20)/114)+1, "seconds": (math.ceil((9+95+7+20)/114)+1)*(9.5+10)},   # suction pipe, can, pipes, group ; one stroke extra to flush ; refill 9.5 s, push 10 s [A]
     "air_released_by_heating_the_can_ml": 95*.019*.85}                   # cold water holds about 19 ml air per litre, most leaves near 90 C
if "--check" in sys.argv: assert R["at_3_bar"]["0.3 ml air"]["encoder_steps"] > 10 and .3*.75 > 2*water; print("PASS 0.3 ml of air moves the piston more than ten encoder steps and is over twice what the water gives")
Path(__file__).with_name("air.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
