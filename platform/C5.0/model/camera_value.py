#!/usr/bin/env python3
"""C5.0: what is the camera worth? (1) in the shot, by changing pressure, (2) between shots, by advice. Run: python3 camera_value.py --check (numpy)
[M] measured by others, [A] assumption. SIMULATED: ranks options, does not predict a real machine."""
import json, math, sys
from pathlib import Path
import numpy as np
R = {}; QC, PC = 1.90, 12.0                                   # puck law, Waszkiewicz 2026, 18.5 g, 58 mm [M]
FP = lambda p: 1-(1-min(max(p, 0), PC)/PC)**4                 # packed coffee: squeezes itself shut as pressure rises
C0, LAM, DOSE = .24827, 17.47, 20.                            # extraction against water, Schmieder 2023 centre point [M, fitted]
EY = lambda g_per_g: 100*C0*LAM/DOSE*(1-np.exp(-np.asarray(g_per_g)*DOSE/LAM))

# ---- 1. One shot, two regions. A weak spot of area share f that starts c times more open than its neighbours.
#  'loose': coffee packed less, obeys the same squeezing law, so its share of the water cannot depend on pressure.
#  'hole' : an open path that does not squeeze shut. Flow grows in proportion to pressure, so its share falls when pressure falls.
#  grow: the spot opens by exp(grow) over 25 s at 9 bar, in proportion to pressure [A]
def shot(policy, kind="hole", f=.03, c=5., grow=.7, stop=40., t_see=6., dt=.05):
    c_t, t, w, wl, P, log = c, 0., 0., 0., 0., []
    g = (lambda p: FP(p)) if kind == "loose" else (lambda p: p/4.4*FP(4.4))        # equal at 4.4 bar, the normal flow-led pressure
    tot = lambda p: QC*((1-f)*FP(p)+f*c_t*g(p))
    def solve(q):
        a, b = 0., 9.
        if tot(b) < q: return b
        for _ in range(40):
            m = (a+b)/2; a, b = (m, b) if tot(m) < q else (a, m)
        return (a+b)/2
    while w < stop and t < 120:
        P = policy(t, solve, t_see); ql = QC*f*c_t*g(P); q = tot(P); w += q*dt; wl += ql*dt; t += dt
        c_t *= math.exp(grow*P/9*dt/25); log.append(P)
    bed, lane = (w-wl)/((1-f)*DOSE), wl/(f*DOSE); e = (1-f)*EY(bed)+f*EY(lane)
    return {"time_s": t, "mean_bar": float(np.mean(log)), "end_bar": log[-1], "share_of_water_through_spot_pct": 100*wl/w, "extraction_pct": float(e), "strength_pct": float(e*DOSE/w), "cup_g": w}
fixed = lambda p: (lambda t, s, ts: p); flow = lambda q: (lambda t, s, ts: s(q))
pol = {"fixed 9 bar": fixed(9.), "fixed 6 bar": fixed(6.), "piston holds the flow, no camera": flow(1.6),
       "camera sees it at 6 s, then 2 bar": lambda t, s, ts: s(1.6) if t < ts else min(2., s(1.6)),
       "camera sees it at 6 s, then half the flow": lambda t, s, ts: s(1.6) if t < ts else s(.8),
       "camera sees it at 6 s, then 9 bar": lambda t, s, ts: s(1.6) if t < ts else 9.}
R["in_shot"] = {k: {n: shot(p, k) for n, p in pol.items()} for k in ("loose", "hole")}
for k in ("loose", "hole"): R["in_shot"][k]["piston holds the flow, 12 g more water"] = shot(flow(1.6), k, stop=52.)
R["in_shot"]["no weak spot"] = shot(flow(1.6), "loose", f=1e-6)
# does the ranking survive other assumptions? camera-then-2-bar against piston alone, extraction points gained
G = [shot(pol["camera sees it at 6 s, then 2 bar"], "hole", f, c, g)["extraction_pct"]-shot(flow(1.6), "hole", f, c, g)["extraction_pct"] for f in (.01, .03, .06) for c in (3., 5., 10.) for g in (0., .7, 1.5)]
H = [shot(flow(1.6), "hole", f, c, g)["extraction_pct"]-shot(fixed(9.), "hole", f, c, g)["extraction_pct"] for f in (.01, .03, .06) for c in (3., 5., 10.) for g in (0., .7, 1.5)]
R["gain_points"] = {"piston flow control over fixed 9 bar": [min(H), float(np.median(H)), max(H)], "camera pressure cut over piston alone": [min(G), float(np.median(G)), max(G)]}

# ---- 2. Forty shots at home. Beginner; faults from preparation; grind to dial in. Detection rates from C4.0 (simulated there).
def home(camera, tools, learn=.10, users=6000, shots=40, seed=3, find=None, false=None, patient=False):
    r = np.random.default_rng(seed); find = find or (.89 if camera else .60); false = false or (.01 if camera else .06)
    p = np.full(users, .45 if not tools else .22)             # chance of a channel per shot; needle tool and level tamper halve it [A]
    g = r.normal(0, .45, users); good = np.zeros((shots, users)); wrong = np.zeros(users); last = np.zeros(users)          # g: log flow error of the grind
    for s in range(shots):
        ch = r.random(users) < p; open_ = np.where(ch, r.uniform(.08, .35, users), 0); read = g+open_+r.normal(0, .08, users)
        called = np.where(ch, r.random(users) < find, r.random(users) < false)
        good[s] = ~ch & (np.abs(g) < .15)
        use = np.where(np.sign(read) == np.sign(last), np.sign(read)*np.minimum(np.abs(read), np.abs(last)), 0) if patient else read   # patient: act only on what two shots agree on
        adj = ~called & (np.abs(use) > .10); wrong += adj & ch
        new = np.where(adj, g-.8*use, g); last = np.where(called, last, read+new-g); g = new+r.normal(0, .03, users)                                    # grind advice, clicks and ageing
        gain = np.where(called & ch, learn*(1. if camera else .35), .01); p = np.maximum(p*(1-gain), .04)   # camera names the place, pressure only says 'uneven' [A]
    return {"good_of_first_10": float(good[:10].sum(0).mean()), "good_of_shots_31_to_40": float(good[30:].sum(0).mean()), "good_of_40": float(good.sum(0).mean()), "wrong_grind_changes_in_40": float(wrong.mean())}
R["home"] = {"nothing extra": home(0, 0), "camera only": home(1, 0), "needle tool and level tamper only": home(0, 1), "tools and camera": home(1, 1),
  "tools, and advice waits for two shots that agree": home(0, 1, patient=True), "tools, waiting and camera": home(1, 1, patient=True)}
R["home_if_advice_teaches"] = {f"{int(100*l)}% fewer faults per message": {"camera only": home(1, 0, l)["good_of_40"], "tools only": home(0, 1, l)["good_of_40"], "tools and camera": home(1, 1, l)["good_of_40"]} for l in (0., .05, .10, .20)}
if "--check" in sys.argv:
    L, O = R["in_shot"]["loose"], R["in_shot"]["hole"]
    s = [shot(fixed(b), "loose", grow=0)["share_of_water_through_spot_pct"] for b in (2., 9.)]; assert abs(s[0]-s[1]) < .2      # same law: pressure cannot change the split
    assert O["piston holds the flow, no camera"]["share_of_water_through_spot_pct"] < O["fixed 9 bar"]["share_of_water_through_spot_pct"]
    assert abs(shot(flow(1.6), "loose", f=1e-6)["mean_bar"]-4.4) < .1
    print("PASS split independent of pressure for loose coffee, flow control beats fixed 9 bar for a hole, 4.4 bar at 1.6 g/s")
Path(__file__).with_name("camera_value.json").write_text(json.dumps(R, indent=1))
if __name__ == "__main__":
    for k in ("loose", "hole"):
        for n, v in R["in_shot"][k].items(): print(f"{k:6}{n:46}", {a: round(b, 1) for a, b in v.items()})
    print({a: round(b, 1) for a, b in R["in_shot"]["no weak spot"].items()}); print(json.dumps({k: R[k] for k in ("gain_points", "home", "home_if_advice_teaches")}, indent=0))
