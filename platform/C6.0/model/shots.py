#!/usr/bin/env python3
"""C6.0 part 2: 4,000 simulated shots per machine, same coffee, grinder, basket size and preparation. Run: python3 shots.py --check
SIMULATED from assumed spreads. It ranks ideas and shows which one matters; it does not predict taste or a real machine."""
import json, sys
from pathlib import Path
import numpy as np
import even_puck as ep
D = 18.; W0 = 36.; QC, PC = 1.90, 12.; FP = lambda p: 1-(1-np.clip(p, 0, PC)/PC)**4
# washing-out table for one column of coffee: water per gram, seconds
ws = np.array([.1, .3, .6, 1, 1.5, 2, 3, 4.5, 7, 12, 25]); ts = np.array([12., 20, 30, 45, 70, 110])
f1 = ep.flow(18., 29.1, nr=3, nz=20); f1["r"] = np.array([5., 20., 27.]); TAB = np.array([[ep.wash(f1, ratio=w, secs=t)["cup_pct"] for t in ts] for w in ws])
def EY(w, t):
    w = np.clip(w, ws[0], ws[-1]); t = np.clip(t, ts[0], ts[-1]); i = np.clip(np.searchsorted(ws, w)-1, 0, len(ws)-2); j = np.clip(np.searchsorted(ts, t)-1, 0, len(ts)-2)
    a = (np.log(w)-np.log(ws[i]))/(np.log(ws[i+1])-np.log(ws[i])); b = (t-ts[j])/(ts[j+1]-ts[j]); return (1-a)*(1-b)*TAB[i, j]+a*(1-b)*TAB[i+1, j]+(1-a)*b*TAB[i, j+1]+a*b*TAB[i+1, j+1]
rimshare = lambda n: ep.O["18 g | "+n]["rim_share_of_water_pct"]/100
def shots(brew="flow", floor="normal basket", heal=0., taste=False, read=False, slow=False, soak=10., N=4000, seed=7, weak_p=.35, grind=.25, patch=.20, flow_err=0., read_err=.05, dose_sd=.15, end_sd=.7, scale=False, rule=.75, off=0.):          # last line of settings: used by C7.0
    r = np.random.default_rng(seed); g = r.normal(0, grind, N); weak = r.random(N) < weak_p; con = np.where(weak, np.exp(r.uniform(np.log(3), np.log(10), N)), 1.)
    mass = np.array([.234]+[.736/6]*6+[.03]); c = np.ones((N, 8)); rs = rimshare(floor); c[:, 0] = rs/(1-rs)*(1-.234)/.234
    c[:, 1:7] = np.exp(patch*r.normal(size=(N, 6))); c[:, 7] = con; c[:, 1:] = np.exp(np.log(c[:, 1:])*(1-heal))                    # heal: share of the unevenness closed by swelling behind a shut tap [unknown]
    g = g+off; K = (c*mass).sum(1)*np.exp(-g); dose = D+r.normal(0, dose_sd, N); end = r.normal(0, end_sd, N); K = K*D/dose if dose_sd != .15 else K; noise = np.exp(r.normal(0, .03, N)); share = c/(c*mass).sum(1)[:, None]
    full = QC*K*FP(9.); Q = full if brew == "9 bar" else np.minimum(1.6, full); fine = np.exp(.6*g)
    def cup(W, Q): t = W/Q+soak; e = EY(share*(W/dose)[:, None], (t*fine)[:, None]); return (e*mass).sum(1), e, t
    if read:                                                                                                                          # pressure while filling tells how tight the puck is; coarse coffee gets more time, fine coffee less
        tight = np.log(np.median(K)/K)+r.normal(0, read_err, N); Q = np.clip(Q*np.exp(rule*np.clip(tight, -.6, .6)), .8, 2.4); Q = np.minimum(Q, full)
    if flow_err: Q = Q*np.exp(np.random.default_rng(seed+1).normal(0, flow_err, N))
    if slow:                                                                                                                          # behind on strength half-way: finish slower
        e0, _, _ = cup(np.full(N, W0), Q); Q = np.where(e0*noise < np.median(e0)-.5, Q*.6, Q)
    W = W0*(dose/D if scale else 1)+end; e, loc, t = cup(W, Q); ref_e = np.median(e); ref_s = ref_e*D/W0
    if taste:                                                                                                                         # stop where strength and extraction together come closest to the cup the user liked
        best = np.full(N, 9e9); Wb = W.copy()
        for x in np.arange(30., 46.1, .5):
            ex, _, _ = cup(np.full(N, x), Q); m = ex*noise; cost = ((m-ref_e)/1.)**2+((m*dose/x-ref_s)/.7)**2; k = cost < best; best[k] = cost[k]; Wb[k] = x
        W = Wb+end*.4; e, loc, t = cup(W, Q)                                                                                          # the tap also cuts the after-drip
    S = e*dose/W; hit = (np.abs(e-ref_e) < 1) & (np.abs(S-ref_s) < .7); sd = np.sqrt((mass*(loc-e[:, None])**2).sum(1)); poor = (mass*(loc < e[:, None]-3)).sum(1)
    return {"extraction_pct": float(e.mean()), "strength_pct": float(S.mean()), "spread_extraction": float(e.std()), "spread_strength": float(S.std()), "same_cup_again_pct": float(100*hit.mean()),
            "uneven_points": float(np.median(sd)), "coffee_left_behind_pct": float(100*poor.mean()), "extraction_with_weak_spot": float(e[weak].mean()), "extraction_without": float(e[~weak].mean()), "same_cup_weak_spot_pct": float(100*hit[weak].mean()), "seconds_10_90": [float(x) for x in np.percentile(t, (10, 90))]}
F = "full-width drain"
CASES = {"Classic: fixed 9 bar, stop by weight": dict(brew="9 bar", soak=5.), "Best rival: soak, controlled flow, stop by weight": dict(),
  "+ full-width floor": dict(floor=F), "+ reads the grind and sets the time": dict(floor=F, read=True), "+ strength sensor, 3 % error": dict(floor=F, read=True, taste=True),
  "+ puck thinner at the wall": dict(floor=F+", puck 3 mm thinner at the wall", read=True), "+ shut tap, if it closes a quarter of the unevenness": dict(floor=F, read=True, heal=.25), "+ shut tap, if it closes half": dict(floor=F, read=True, heal=.5),
  "Rival that also reads the grind, normal basket": dict(read=True)}
R = {k: shots(**v) for k, v in CASES.items()}
b, o = CASES["Best rival: soak, controlled flow, stop by weight"], CASES["+ reads the grind and sets the time"]
R["does_the_order_hold"] = [{"weak_p": p, "grind": gr, "patch": pa, "rival": shots(**b, weak_p=p, grind=gr, patch=pa)["same_cup_again_pct"], "ours": shots(**o, weak_p=p, grind=gr, patch=pa)["same_cup_again_pct"]} for p in (.1, .35, .6) for gr in (.1, .25, .4) for pa in (.1, .3)]
if "--check" in sys.argv:
    x = shots(weak_p=0, grind=0, patch=0, floor="full-width drain"); assert x["spread_extraction"] < .4; assert abs(EY(np.array(2.), np.array(22.4))-19.5*25/20.5) < 1.2      # Schmieder curve at 1:2, same scaling
    print("PASS no disturbance gives the same cup; ours at least equal in", sum(z["ours"] >= z["rival"] for z in R["does_the_order_hold"]), "of", len(R["does_the_order_hold"]), "settings")
Path(__file__).with_name("shots.json").write_text(json.dumps(R, indent=1))
if __name__ == "__main__":
    for k in CASES: print(f"{k:52}", {a: (round(v, 2) if not isinstance(v, list) else [round(q) for q in v]) for a, v in R[k].items()})
    for z in R["does_the_order_hold"]: print({k: round(v, 2) for k, v in z.items()})
