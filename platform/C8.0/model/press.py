#!/usr/bin/env python3
"""C8.0: what does a press on the coffee add, on top of the best thing a rival can already do? Run: python3 press.py --check
Law [M, fitted by Waszkiewicz et al., arXiv 2512.21528]: resistance grows with the load carried by the grains. Water pressure loads the
bottom of the puck and leaves the top at zero. A press adds the same load everywhere:  Q = 1.90 K [(1-s/12)^4 - (1-(s+P)/12)^4], s = press, P = water, bar.
UNKNOWN: how much of a weak spot closes under the press. It is swept from nothing to most. SIMULATED: ranks ideas, does not predict taste."""
import json, sys, warnings
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parents[2]/"C6.0/model")); chk = "--check" in sys.argv; sys.argv = sys.argv[:1]; warnings.filterwarnings("ignore")
import shots as S
D, W0, QC, PC = 18., 36., 1.90, 12.; SMAX, SUM = 5., 10.                                 # press limit; press + water limit, so basket and handle see little more than a 9 bar machine
F = lambda s, P: np.clip(1-s/PC, 0, 1)**4-np.clip(1-(s+P)/PC, 0, 1)**4
def P_for(q, s):                                                                          # water pressure that gives flow q (in units of 1.90 K) under press s
    a = np.clip(1-s/PC, 0, 1)**4-q; return np.where(a > 0, PC*(1-np.clip(a, 0, 1)**.25)-s, 99.)
def run(press=False, close=0., N=20000, seed=7, grind=.25, off=0., weak_p=.35, crack_p=.0, size=(3, 10), target_P=7., fix=False):
    r = np.random.default_rng(seed); g = r.normal(0, grind, N)+off; mass = np.array([.234]+[.736/6]*6+[.03]); rs = S.rimshare("paper under the puck")
    c = np.ones((N, 8)); c[:, 0] = rs/(1-rs)*(1-.234)/.234; c[:, 1:7] = np.exp(.20*r.normal(size=(N, 6))); lo, hi = np.log(size)
    c[:, 7] = np.where(r.random(N) < weak_p, np.exp(r.uniform(lo, hi, N)), 1.); crack = r.random(N) < crack_p; big = np.exp(r.uniform(lo, hi, N)); e1, e2, e3 = r.normal(0, .05, N), r.normal(0, .03, N), r.normal(0, .7, N)
    def even(c, s): h = close*np.clip(s/3., 0, 1); d = c.copy(); d[:, 1:] = np.exp(np.log(c[:, 1:])*(1-h)[:, None]); return d    # "close": share of the unevenness gone at 3 bar of press [unknown]
    K0 = (c*mass).sum(1)*np.exp(-g); tight = -np.log(K0/KM)+e1; q = 1.6*np.exp(.75*np.clip(tight, -.6, .6)) if not fix else np.full(N, 1.6); q = np.clip(q, .8, 2.4)       # same grind rule for both machines
    s = np.zeros(N)
    if press:                                                                             # raise the press until the wanted flow needs the wanted water pressure
        for x in np.arange(1., SMAX+.01, .1): kx = (even(c, np.full(N, x))*mass).sum(1)*np.exp(-g)*np.exp(-e1); need = P_for(q/(QC*kx), x); s = np.where((need <= target_P) & (x+need <= SUM), x, s)
    c1 = even(c, s); K1 = (c1*mass).sum(1)*np.exp(-g); lim = np.minimum(9., SUM-s) if press else np.full(N, 9.); q = np.minimum(q*np.exp(e2), QC*K1*F(s, lim)); P1 = P_for(q/(QC*K1), s)
    c2 = c1.copy(); c2[:, 7] = np.where(crack, np.maximum(c1[:, 7], big), c1[:, 7])                                                                                          # a crack opens after 40 % of the water
    if press: c2[:, 7] = np.where(crack, np.exp(np.log(c2[:, 7])*(1-close)), c2[:, 7])                                                                                        # stop, press to 3 bar or more, go on
    sh = lambda c: c/(c*mass).sum(1)[:, None]; W = W0+e3; wt = (.4*sh(c1)+.6*sh(c2))*(W/D)[:, None]; t = W/q+10; e = S.EY(wt, (t*np.exp(.6*g))[:, None]); E = (e*mass).sum(1); st = E*D/W
    return E, st, np.sqrt((mass*(e-E[:, None])**2).sum(1)), P1, s, crack
_r = np.random.default_rng(7)
_c = np.exp(.20*_r.normal(size=(20000, 6))); _rs = S.rimshare("paper under the puck"); KM = float(np.median(_rs/(1-_rs)*(1-.234)+_c.mean(1)*.736+.03))
ref = run(); RE, RS = np.median(ref[0]), np.median(ref[1])
def stat(**k):
    E, st, u, P, s, cr = run(**k); return {"same_cup_pct": float(100*((abs(E-RE) < 1) & (abs(st-RS) < .7)).mean()), "extraction_pct": float(E.mean()), "uneven_points": float(u.mean()), "worst_tenth_uneven": float(np.percentile(u, 90)), "between_5_and_9_bar_pct": float(100*((P > 5) & (P <= 9.05)).mean()), "water_bar_10_50_90": [float(x) for x in np.percentile(P, (10, 50, 90))], "press_bar_10_50_90": [float(x) for x in np.percentile(s, (10, 50, 90))]}
KINDS = {"best rival: adapts flow, paper": dict(), "press closes nothing": dict(press=True), "press closes a quarter": dict(press=True, close=.25), "press closes half": dict(press=True, close=.5), "press closes three quarters": dict(press=True, close=.75)}
SIT = {"normal days": dict(), "ground far too coarse": dict(off=-.8), "ground too fine": dict(off=.5), "a crack opens in every shot": dict(crack_p=1., size=(5, 20))}
R = {a: {k: stat(**v, **b) for k, v in KINDS.items()} for a, b in SIT.items()}
R["authority"] = {f"{x:.0f} bar press": {"flow_at_6_bar_g_s": float(QC*F(x, 6.)), "force_N": x*1e5*np.pi*.029**2} for x in range(6)}
R["gusher"] = {"flow_at_6_bar_without": float(QC*3*F(0., 6.)), "press_needed_bar": float(next(x for x in np.arange(0, 6, .05) if QC*3*F(x, 6.) <= 1.6))}
# ---- working point: grind a bit coarser on purpose, so that in normal use the press is half on and can move both ways
B = -.45; KP = dict(press=True, target_P=6.)
def own(ref, **k):                                                                        # judged against the machine's own normal cup
    r0 = run(**ref); e0, s0 = np.median(r0[0]), np.median(r0[1]); E, st, u, P, s, cr = run(**k); return {"same_cup_pct": float(100*((abs(E-e0) < 1) & (abs(st-s0) < .7)).mean()), "extraction_pct": float(E.mean()), "uneven_points": float(u.mean()), "between_5_and_9_bar_pct": float(100*((P > 5) & (P <= 9.05)).mean()), "press_median": float(np.median(s)), "water_median": float(np.median(P))}
R["grind_error"] = []
for d in np.arange(-.8, .81, .2):
    row = {"error": float(d)}
    for n, k in {"rival": dict(), "rival, coarser too": dict(off=B), "press closes nothing": dict(off=B, **KP), "press closes half": dict(off=B, close=.5, **KP)}.items(): row[n] = own({**k, "crack_p": .2}, **{**k, "crack_p": .2, "grind": .05, "off": k.get("off", 0)+d})
    R["grind_error"].append(row)
R["month"] = {n: own({**k, "crack_p": .2}, **{**k, "crack_p": .2}) for n, k in {"rival": dict(), "rival, coarser too": dict(off=B), "press closes nothing": dict(off=B, **KP), "press closes a quarter": dict(off=B, close=.25, **KP), "press closes half": dict(off=B, close=.5, **KP), "press closes three quarters": dict(off=B, close=.75, **KP)}.items()}
# ---- the shot worth saving: a big crack opens after 40 % of the water, everything else is fine. All at the same coarser grind
G = dict(off=B, grind=.05, weak_p=0.); R["crack"] = {n: own(k, **{**k, "crack_p": 1., "size": (8, 20)}) for n, k in {"rival": G, "press closes nothing": {**G, **KP}, "press closes a quarter": {**G, **KP, "close": .25}, "press closes half": {**G, **KP, "close": .5}, "press closes three quarters": {**G, **KP, "close": .75}}.items()}
R["crack"]["rival, usual grind"] = own({**G, "off": 0.}, **{**G, "off": 0., "crack_p": 1., "size": (8, 20)})
# ---- first principles by hand
km = 1.6e-6/(np.pi*.029**2)*.012/6e5; R["by_hand"] = {"water_split_10x_spot_of_3pct": {"share_before_pct": 3., "share_after_pct": 100*.3/(.3+.97)}, "pressure_drop_when_it_opens_pct": float(100*(1-P_for(1.6/(1.9*1.27), 0.)/P_for(1.6/1.9, 0.))),
  "seconds_to_respond": [float(.4*.012**2/(km*M)) for M in (1e7, 3e6)], "strength_below_which_a_hole_closes_kPa_at_3_bar": 300/6}
A, dT = np.pi*.028**2, 75; R["cushion"] = {"area_cm2": A*1e4, "fill_ml_for_13_mm": A*.013*1e6, "s_to_fill_at_9_ml_s": A*.013*1e6/9, "heat_loss_W_3mm": .2/.003*A*dT, "cooling_C_at_1.6_ml_s": .2/.003*A*dT/(1.6*4.19), "handle_force_N": {"9 bar machine": 9e5*np.pi*.029**2, "10 bar, water plus press": 1e6*np.pi*.029**2}}
if chk:
    assert abs(QC*F(0., 9.)-1.90*(1-.25**4)) < 1e-9; a, b = R["normal days"]["best rival: adapts flow, paper"], R["normal days"]["press closes nothing"]; assert b["between_5_and_9_bar_pct"] > a["between_5_and_9_bar_pct"]; assert abs(a["extraction_pct"]-24.5) < .4; m = R["month"]; assert abs(m["press closes nothing"]["same_cup_pct"]-m["rival, coarser too"]["same_cup_pct"]) < 2
    print("PASS law matches the paper at zero press; rival case matches C7.0; a press that closes nothing gains no repeatability")
Path(__file__).with_name("press.json").write_text(json.dumps(R, indent=1))
if __name__ == "__main__":
    for a in SIT:
        print("--", a)
        for k, v in R[a].items(): print(f"   {k:34}", {x: (round(y, 1) if not isinstance(y, list) else [round(z, 1) for z in y]) for x, y in v.items()})
    for z in R["grind_error"]: print(round(z["error"], 1), {n: {a: round(b, 1) for a, b in v.items()} for n, v in z.items() if n != "error"})
    for n, v in R["crack"].items(): print("crack", n, {a: round(b, 1) for a, b in v.items()})
    for n, v in R["month"].items(): print("month", n, {a: round(b, 1) for a, b in v.items()})
    print(json.dumps({k: R[k] for k in ("by_hand", "authority", "gusher", "cushion")}))
