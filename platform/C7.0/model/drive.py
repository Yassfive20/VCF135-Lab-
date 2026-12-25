#!/usr/bin/env python3
"""C7.0: does a pump make a worse cup than the piston, and do normal baskets fit? Run: python3 drive.py --check
[M] stated by others, [A] assumption, [E] estimate. SIMULATED: ranks, does not predict."""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[2]/"C6.0/model")); chk = "--check" in sys.argv; sys.argv = sys.argv[:1]
import warnings; warnings.filterwarnings("ignore")
import shots as S
R = {}; F = "paper under the puck"
# ---- same coffee, grinder, preparation, recipe and paper. Only the drive differs. 5 % is the error of reading the puck itself, in all rows [A]
DR = {"piston, 0.3 % flow error": .003, "pump, strokes counted, 3 % (Decent's claim)": .03, "pump with a simple flow meter, 15 %": .15}
R["cup"] = {n: S.shots(floor=F, read=True, flow_err=e, read_err=math.hypot(.05, e), N=20000) for n, e in DR.items()}
R["seeds"] = [[S.shots(floor=F, read=True, flow_err=e, read_err=math.hypot(.05, e), seed=s)["same_cup_again_pct"] for e in (.003, .03)] for s in range(20, 30)]
# ---- one vibration pump of the EP5 kind: 650 ml/min free, about 250 at 9 bar [typical curve, A], 50 strokes a second
def pump(bar): return max(0, 650-(650-250)/9*bar)/60
R["pump"] = {f"{b} bar": {"max_ml_s": pump(b), "one_stroke_ml": pump(b)/50} for b in (0, 5, 9)}
R["fill_27_ml_s"] = {"one pump": 27/pump(1), "two pumps": 27/2/pump(1), "piston at 8 ml/s": 27/8}
R["heater_reach_C"] = {"350 W at 1.6 ml/s": 350/(1.6*4.19)}
# ---- normal baskets: how far below the rim does the coffee end? heights from the VST sheet [M], 58 mm, 0.50 g/ml tamped [A]
area = math.pi*2.9**2; top = lambda g, h: h-g/.5/area*10
R["free_mm_above_coffee"] = {f"{b} g basket": {"with its own dose": top(b, h), "2 g less": top(b-2, h)} for b, h in ((15, 22.), (18, 24.2), (20, 26.), (22, 28.), (25, 30.))}; R["free_mm_above_coffee"]["12 g in the 15 g basket"] = top(12, 22.)
# ---- parts that differ, euro at about 1,000 a year [E, no quotes]
P = {"piston": {"motor, driver, screw, cylinder, seals, belt (C1.0)": (60, 75), "valve block with sloped bores": (15, 25)}, "pump": {"two vibration pumps and mounts": (16, 24), "pulse damper, relief valve, drive electronics": (12, 18), "simple valve block": (8, 12)}}
tot = {k: [sum(v[i] for v in d.values()) for i in (0, 1)] for k, d in P.items()}; save = [tot["piston"][i]-tot["pump"][i] for i in (0, 1)]
price = lambda parts, extra, keep: (parts+extra)/(1-keep)*1.2
R["cost"] = {"parts": P, "total": tot, "saving": save, "price_20000_a_year": {"piston (C6.0)": [price(215, 45, .35), price(290, 45, .35)], "pump": [price(215-.7*save[0], 45, .35), price(290-.7*save[1], 45, .35)]},
  "price_1000_a_year": {"piston (C6.0)": [price(305, 60, .4), price(415, 60, .4)], "pump": [price(305-save[0], 60, .4), price(415-save[1], 60, .4)]}, "kg_saved": 1.1+.35+.75+.70+.30-.9}
R["paper_eur_per_year_3_shots_a_day"] = [3*365*c for c in (.02, .05)]
if chk:
    a, b = (R["cup"][k]["same_cup_again_pct"] for k in list(DR)[:2]); assert abs(a-b) < 3
    v = [x["with its own dose"] for k, x in R["free_mm_above_coffee"].items() if isinstance(x, dict)]; assert max(v)-min(v) < 1
    print("PASS pump within 3 points of the piston; free height differs by less than 1 mm across five baskets")
Path(__file__).with_name("drive.json").write_text(json.dumps(R, indent=1))
if __name__ == "__main__":
    for k, v in R["cup"].items(): print(f"{k:48}", {a: round(v[a], 2) for a in ("same_cup_again_pct", "extraction_pct", "spread_strength", "uneven_points")})
    print(json.dumps({k: v for k, v in R.items() if k != "cup"}, indent=0))
