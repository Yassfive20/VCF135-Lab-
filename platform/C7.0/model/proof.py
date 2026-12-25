#!/usr/bin/env python3
"""C7.0: try to break our own claim. Ordinary use, not expert use. Run: python3 proof.py --check
SIMULATED from assumed habits [A]. Rows are kinds of machine, not brands. Taste is not simulated."""
import json, sys, itertools, warnings
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parents[2]/"C6.0/model")); chk = "--check" in sys.argv; sys.argv = sys.argv[:1]; warnings.filterwarnings("ignore")
import shots as S
P, N0 = "paper under the puck", "normal basket"; H = dict(dose_sd=1., N=20000)                    # scooped dose, 1 g spread, for everyone who does not weigh
M = {"about 500 euro today: fixed 9 bar, stopped by eye": dict(brew="9 bar", soak=5., end_sd=3., **H), "same, with a kitchen scale and care": dict(brew="9 bar", soak=5., end_sd=1.),
     "top machine, fixed recipe, stops by weight": dict(H), "top machine, expert: weighs, adapts, uses paper": dict(floor=P, read=True, N=20000),
     "ours: weighs, adapts, paper": dict(floor=P, read=True, scale=True, flow_err=.03, read_err=.058, **H)}
R = {"use": {k: S.shots(**v) for k, v in M.items()}}; o = M["ours: weighs, adapts, paper"]
R["break_it"] = {"as designed": S.shots(**o), "paper does nothing": S.shots(**{**o, "floor": N0}), "grind rule only half right": S.shots(**{**o, "rule": .35}), "grind rule useless": S.shots(**{**o, "rule": 0.}),
     "grind rule backwards": S.shots(**{**o, "rule": -.35}), "paper and rule both fail": S.shots(**{**o, "floor": N0, "rule": 0.})}
R["other_habits"] = []
for p, g, d in itertools.product((.1, .35, .6), (.1, .25, .4), (.3, 1., 1.6)):
    k = dict(weak_p=p, grind=g, dose_sd=d, N=5000); f = lambda n: S.shots(**{**M[n], **k})["same_cup_again_pct"]
    R["other_habits"].append([p, g, d]+[f(n) for n in list(M)[:1]+list(M)[2:3]+list(M)[4:]])
A = np.array(R["other_habits"]); R["lead_points"] = {"over 500 euro machine": [float(x) for x in np.percentile(A[:, 5]-A[:, 3], (0, 50, 100))], "over top machine with a fixed recipe": [float(x) for x in np.percentile(A[:, 5]-A[:, 4], (0, 50, 100))]}
# how many shots does the paper test need? 10 against 10, shot-to-shot spread 1 point, real gain g
rng = np.random.default_rng(1); R["test_power"] = {}
for gain in (0., .75, 1.5, 2.1):
    a, b = rng.normal(0, 1., (20000, 10)), rng.normal(gain, 1., (20000, 10)); t = (b.mean(1)-a.mean(1))/np.sqrt((a.var(1, ddof=1)+b.var(1, ddof=1))/10); R["test_power"][f"real gain {gain} points"] = float(100*(t > 1.734).mean())      # one-sided 5 %, 18 degrees of freedom
if chk: assert R["lead_points"]["over 500 euro machine"][0] > 0; print("PASS ours ahead of the 500 euro kind in all", len(A), "habit combinations")
Path(__file__).with_name("proof.json").write_text(json.dumps(R, indent=1))
if __name__ == "__main__":
    for t in ("use", "break_it"):
        for k, v in R[t].items(): print(f"{t:9}{k:52}", {a: round(v[a], 1) for a in ("same_cup_again_pct", "extraction_pct", "uneven_points")}, "strength spread", round(v["spread_strength"], 2))
    print(R["lead_points"], R["test_power"])
