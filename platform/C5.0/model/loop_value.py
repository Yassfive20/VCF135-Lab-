#!/usr/bin/env python3
"""C5.0: which signal should the machine react to, and what would make it clearly better than machines on sale? Run: python3 loop_value.py --check (numpy)
[A] assumption. SIMULATED users, grinders and coffees: ranks strategies, says nothing about any named product."""
import json, sys
from pathlib import Path
import numpy as np
R = {}
# ---- 1. Flow from the scale against flow from the piston. Scale: 0.1 g noise, 10 readings a second, line fitted over a window. [A]
def scale_flow(win, noise=.1, hz=10): t = np.arange(0, win+1e-9, 1/hz); return noise/np.sqrt(((t-t.mean())**2).sum())
R["flow_signal"] = {"scale_error_g_s": {f"{w}s window": float(scale_flow(w)) for w in (.5, 1., 2.)}, "scale_delay_s": {f"{w}s window": w/2+.16+.3 for w in (.5, 1., 2.)},   # half the window, fall of 13 cm, drips and filtering [A]
  "piston_ml_per_motor_step": np.pi*2.2**2/4*4*.5/200/2, "first_drop_after_s": "5 to 10: until then the scale reads nothing"}

# ---- 2. Reaching a good cup with a new bag of coffee. g = log error of the flow at this grind; the user's own grinder, which answers differently to a click from the next one.
def bag(policy, users=20000, shots=12, seed=4, bad=.15):
    r = np.random.default_rng(seed); g = r.normal(0, .50, users); true = np.exp(r.normal(np.log(.12), .35, users)); est = np.full(users, .12)   # change of log flow per click [A]
    ok = np.zeros((shots, users)); lg = lm = None
    for s in range(shots):
        ch = r.random(users) < bad; read = g+np.where(ch, r.uniform(.1, .35, users), 0)+r.normal(0, .08, users); flagged = ch & (r.random(users) < policy.get("flag", 0))
        lim = policy["cup_tolerance"]; ok[s] = ~ch & (np.abs(g) < lim)
        if policy["grind"] == "one click": m = np.where(np.abs(read) > .18, -np.sign(read), 0.)
        else: m = -np.round(read/est)
        m = np.where(flagged | (np.abs(read) < .10), 0, np.clip(m, -8, 8))
        if policy.get("learn") and lg is not None:
            use = (np.abs(lm) >= 1) & ~flagged; est = np.where(use, np.clip(.4*est+.6*(read-lg)/np.where(lm == 0, 1, lm), .04, .35), est)
        slip = r.random(users) < policy.get("skip", 0); m = np.where(slip, 0, m)                                       # advice not followed
        lg, lm = read, m; g = g+true*m+r.normal(0, .03, users)
    first = np.where(ok.any(0), ok.argmax(0)+1, shots+1)
    return {"median_first_good_shot": float(np.median(first)), "90pct_have_one_by": float(np.percentile(first, 90)), "good_of_first_5": float(ok[:5].sum(0).mean()), "good_of_12": float(ok.sum(0).mean())}
# cup_tolerance: how wrong the grind may be before the cup suffers. A machine that holds the flow and adjusts the amount of water widens it [A]
R["new_bag"] = {
 "fixed pressure, user moves one click by shot time": bag(dict(grind="one click", cup_tolerance=.18, skip=.15)),
 "holds the flow, phone gives the number of clicks": bag(dict(grind="whole clicks", cup_tolerance=.32, learn=True, flag=.6, skip=.15))}
R["same_without_wider_tolerance"] = {"phone gives the number of clicks": bag(dict(grind="whole clicks", cup_tolerance=.18, learn=True, flag=.6, skip=.15))}
if "--check" in sys.argv:
    n = list(R["new_bag"].values()); assert n[1]["good_of_first_5"] > n[0]["good_of_first_5"]; print("PASS")
Path(__file__).with_name("loop_value.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
