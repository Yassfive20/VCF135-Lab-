#!/usr/bin/env python3
"""C6.0 part 1: why the rim of the puck stays under-extracted, and what a full-width drain does. Run: python3 even_puck.py --check
Steady Darcy flow in an axisymmetric puck, then washing-out of solubles cell by cell. [M] measured by others, [A] assumption. The puck condition is chosen to match two measured cases (Ribes 2020), so it explains them; it does not prove the cause."""
import json, sys
from pathlib import Path
import numpy as np
R0 = 29.0                                             # mm, puck radius
MU, DP = 3.2e-4, 6e5                                  # water at 90 C, Pa s ; pressure across puck, Pa [A]
def flow(dose=18., hole_r=24.5, T=0., nr=40, nz=20, rho=.50, skin=1., rim_k=1., dome=0.):
    """T: how easily water runs sideways in the layer under the puck, relative to the whole puck (k*thickness / k*thickness).
    skin: the lowest tenth of the puck is this many times denser to flow, because the water squeezes the coffee against the floor. rim_k: permeability of the outer 4 mm.
    dome: puck this many mm thinner at the wall than in the middle (negative: thinner in the middle, as a convex tamper leaves it). Returns cell fluxes for unit mean permeability."""
    dr = R0/nr; r = (np.arange(nr)+.5)*dr; re = np.arange(nr+1)*dr; A = np.pi*(re[1:]**2-re[:-1]**2)
    h = dose/rho/(np.pi*R0**2)*1e3+dome*(.5-(r/R0)**2); H = float((h*A).sum()/A.sum()); dz = h/nz                          # column depth; cells follow the shape
    N = nr*nz+nr; idx = lambda i, j: j*nr+i; M = np.zeros((N, N)); b = np.zeros(N); K = np.ones((nz, nr)); K[-max(1, nz//10):] /= skin; K[:, r > R0-4] *= rim_k; hm = lambda a, c: 2*a*c/(a+c)                    # last nr unknowns: drain layer pressure
    def link(a, c, g): M[a, a] += g; M[c, c] += g; M[a, c] -= g; M[c, a] -= g
    for j in range(nz):
        for i in range(nr):
            if i < nr-1: link(idx(i, j), idx(i+1, j), 2*np.pi*re[i+1]*(dz[i]+dz[i+1])/2/dr*hm(K[j, i], K[j, i+1]))
            if j < nz-1: link(idx(i, j), idx(i, j+1), A[i]/dz[i]*hm(K[j, i], K[j+1, i]))
    for i in range(nr):
        M[idx(i, 0), idx(i, 0)] += A[i]*K[0, i]/(dz[i]/2); b[idx(i, 0)] += A[i]*K[0, i]/(dz[i]/2)                                # top: full-width water at pressure 1
        d = nz*nr+i; link(idx(i, nz-1), d, A[i]*K[-1, i]/(dz[i]/2))
        if i < nr-1: link(d, d+1, 2*np.pi*re[i+1]*max(T, 1e-9)*H/dr)
        if r[i] < hole_r: M[d, d] += A[i]*1e4                                                              # open to the cup
    p = np.linalg.solve(M, b); P = p[:nz*nr].reshape(nz, nr)
    qz = np.zeros((nz+1, nr)); qz[0] = A*K[0]*(1-P[0])/(dz/2); qz[1:-1] = A*(P[:-1]-P[1:])/dz*hm(K[:-1], K[1:]); qz[-1] = A*K[-1]*(P[-1]-p[nz*nr:])/(dz/2)
    qr = np.zeros((nz, nr+1)); qr[:, 1:-1] = 2*np.pi*re[1:-1]*(dz[1:]+dz[:-1])/2/dr*(P[:, :-1]-P[:, 1:])*hm(K[:, :-1], K[:, 1:])
    return dict(qz=qz, qr=qr, A=A, r=r, re=re, H=H, dz=dz, dose=dose)
def wash(f, ratio=2.5, secs=28., ring=False, eps=.40, soluble=.32, fast=.55, kf=2., ks=.033, csat=.55):
    """solubles: a fast part near broken cells and a slow part inside grains, release slows as the water fills up Set to follow the cup curve of Schmieder 2023, scaled to 25 % at 1:2.5 [fitted]"""
    V = f["A"]*f["dz"]*1e-3; nz = f["qz"].shape[0]-1; m = f["dose"]*V[None]/(V.sum()*nz)*np.ones((nz, 1))          # g coffee per cell
    Q = f["dose"]*ratio/secs; s = Q/f["qz"][0].sum(); qz, qr = f["qz"]*s, f["qr"]*s; pv = eps*V[None]*np.ones((nz, 1))
    c = np.zeros_like(m); sf, sl = m*soluble*fast, m*soluble*(1-fast); dt = .3*min((pv/np.maximum(qz[1:], 1e-12)).min(), .5); out = 0.; t = 0.; ce = None
    while t < secs:
        g = np.clip(1-c/csat, 0, 1); a, b_ = sf*kf*g*dt, sl*ks*g*dt; sf -= a; sl -= b_
        up = np.vstack([np.zeros(c.shape[1]), c])*np.maximum(qz, 0); L = np.maximum(qr, 0)[:, 1:]*c; Rt = np.maximum(-qr, 0)[:, :-1]*c
        inflow = up[:-1]+np.hstack([np.zeros((nz, 1)), L[:, :-1]])+np.hstack([Rt[:, 1:], np.zeros((nz, 1))]); leave = np.maximum(qz[1:], 0)*c+L+Rt
        c += (a+b_+(inflow-leave)*dt)/pv; out += up[-1].sum()*dt; t += dt
    ey = 100*(1-(sf+sl)/(m*soluble))*soluble-100*c*pv/m                                                         # washed out of each cell; dissolved but still in the wet puck does not count
    rim = f["r"] > R0*np.sqrt(.75); ce = f["r"] < R0*np.sqrt(.25); w = lambda k: float((ey*m)[:, k].sum()/m[:, k].sum())
    prof = [(float(x), float(y)) for x, y in zip(f["r"][::3], ((ey*m).sum(0)/m.sum(0))[::3])]
    extra = {"map": ey} if ring else {}
    return {**extra, "cup_pct": float(100*out/f["dose"]), "rim_quarter_pct": w(rim), "centre_quarter_pct": w(ce), "worst_spot_pct": float(ey.min()), "rim_over_centre": w(rim)/w(ce), "profile_mm_pct": prof, "_mean": float((ey*m).sum()/m.sum())}
def rim_flow(f): k = f["r"] > R0*np.sqrt(.75); return float(f["qz"][f["qz"].shape[0]//2, k].sum()/f["qz"][0].sum())
O = {"measured_by_Ribes_2020_12g": {"normal": {"centre": 25, "middle": 23, "rim": 13, "cup": 21}, "paper under the puck": {"centre": 25, "middle": 24, "rim": 22, "cup": 24}}}
# holes alone, then the condition that comes closest to the measurement. Three causes, two measured cases: not a unique answer.
SKIN, RIMK, BLOCK = 10., .40, 21.5                    # dense floor layer, tighter coffee at the wall, outermost holes choked by fines [A, chosen to match the "normal" and "paper" rows]
O["holes alone, 12 g"] = wash(flow(12., 24.5)); K = dict(skin=SKIN, rim_k=RIMK)
for dose in (12., 18.):
    for n, (hr, T, *dm) in {"normal basket": (BLOCK, 0), "paper under the puck": (BLOCK, 5.), "full-width drain": (28.5, 5.), "full-width drain, puck 3 mm thinner at the wall": (28.5, 5., 3.), "normal basket, puck 2 mm thinner in the middle": (BLOCK, 0, -2.)}.items():
        f = flow(dose, hr, T, **K, dome=dm[0] if dm else 0.); O[f"{int(dose)} g | {n}"] = {**wash(f, 2.5 if dose == 12 else 2.0), "rim_share_of_water_pct": 100*rim_flow(f), "depth_mm": f["H"]}
kp = MU*2e-6*.0136/(2.642e-3*DP)                       # permeability of a brewing puck from 2 ml/s, 13.6 mm, 6 bar
O["layer"] = {"puck_permeability_m2": kp, "puck_k_times_depth_m3": kp*.0136, "layer_needed_for_T5_permeability_m2_if_0.5mm": 5*kp*.0136/.0005}
if "--check" in sys.argv:
    f = flow(18., 29.1, 0); k = f["r"] > R0*np.sqrt(.75); assert abs(rim_flow(f)-f["A"][k].sum()/f["A"].sum()) < .005     # open floor: rim gets its fair share
    a, b, c = (O["12 g | "+n] for n in ("normal basket", "paper under the puck", "full-width drain")); assert abs(a["rim_quarter_pct"]-13) < 2.5 and abs(b["rim_quarter_pct"]-22) < 1.5 and abs(a["cup_pct"]-21) < 1.2
    z = wash(q0 := flow(18.)); assert abs(z['_mean']-z['cup_pct']) < .05                                             # what leaves the puck is in the cup
    q = q0; assert abs(q["qz"][0].sum()/q["qz"][-1].sum()-1) < 1e-6; print("PASS water in = water out, open floor gives the rim its fair share, washed-out coffee is in the cup, close to both measured cases")
Path(__file__).with_name("even_puck.json").write_text(json.dumps(O, indent=1))
if __name__ == "__main__":
    for k, v in O.items(): print(k, v) if k.startswith("measured") else print(f"{k:52}", {a: (round(b, 2) if abs(b) > .01 else b) for a, b in v.items() if not isinstance(b, list)})
