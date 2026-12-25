#!/usr/bin/env python3
"""C2.0 additions: squeezing the puck, zoned feed, milk steam. Run: python3 active_puck.py --check  (numpy)
[M] measured by cited source  [P] physical property  [A] assumption. Nothing here is a machine measurement."""
import json, math, sys
from pathlib import Path
import numpy as np
R = {}
# ---- 1. Squeeze. Waszkiewicz 2026 law: Q = Qc[F(P)] with F(p)=1-(1-p/12)^4, i.e. local conductivity ~ (1-s/12)^3
#      where s is the stress carried by the grounds. A plate adding stress s0 shifts the integral:  Q = Qc[F(s0+P)-F(s0)]
#      Extrapolation: the paper never applied a separate mechanical load. [A]
QC, PC, AREA = 1.90, 12.0, math.pi*58.5e-3**2/4
F = lambda p: 1-(1-np.clip(p/PC, 0, 1))**4
Q = lambda P, s0=0., k=1.: QC*k*(F(s0+P)-F(s0))
def squeeze_needed(k, target, P):
    lo, hi = 0., 8.
    if Q(P, 0, k) <= target: return 0.
    for _ in range(50):
        m = (lo+hi)/2; lo, hi = (m, hi) if Q(P, m, k) > target else (lo, m)
    return lo
R["squeeze_flow_at_6bar"] = {f"{s}bar": {"flow": float(Q(6, s)), "change_pct": float(100*(Q(6, s)/Q(6)-1)), "force_N": s*1e5*AREA} for s in (0, .5, 1, 1.5, 2, 3)}
R["squeeze_to_hold_1p6_at_6bar"] = {f"{int(100*(k-1))}pct_too_open": {"bar": squeeze_needed(k, 1.6, 6), "force_N": squeeze_needed(k, 1.6, 6)*1e5*AREA} for k in (1.1, 1.25, 1.5, 2.0)}

# ---- 2. Zoned feed. 2-D Darcy slab, 58 x 10 mm, weak lane 3 mm wide through full depth, relative permeability c.
#      Top boundary: open headspace (one pressure) or a plate touching the bed whose holes each carry a resistance
#      worth `ratio` times the resistance of the healthy bed below them.
def slab(c, ratio, depth=1.0, skin=1.0, nx=116, nz=20, W=58., H=10., lane=3.):
    dx, dz = W/nx, H/nz; x = (np.arange(nx)+.5)*dx; k = np.ones((nz, nx))
    k[:max(1, round(depth*nz)), abs(x-W/2) < lane/2] = c
    n = nx*nz; A = np.zeros((n, n)); b = np.zeros(n); idx = lambda i, j: i*nx+j
    hm = lambda a, b_: 2*a*b_/(a+b_)
    top = np.zeros(nx)
    for i in range(nz):
        for j in range(nx):
            r = idx(i, j)
            for di, dj, g in ((0, 1, dz/dx), (1, 0, dx/dz)):
                if i+di < nz and j+dj < nx:
                    t = hm(k[i, j], k[i+di, j+dj])*g; q = idx(i+di, j+dj)
                    A[r, r] += t; A[q, q] += t; A[r, q] -= t; A[q, r] -= t
            if i == 0:
                t = dx/(dz/2/k[i, j]+ratio*H); top[j] = t; A[r, r] += t; b[r] += t
            if i == nz-1: A[r, r] += dx*k[i, j]/(dz/2)
    p = np.linalg.solve(A, b).reshape(nz, nx)
    qin = top*(1-p[0]); qout = dx*k[-1]*p[-1]/(dz/2); m = abs(x-W/2) < lane/2
    return {"total": float(qin.sum()), "bal": float(qin.sum()-qout.sum()), "lane_out": float(qout[m].sum()/qout.sum()),
            "lane_area": float(m.mean()), "healthy_cv": float(np.std(qout)/np.mean(qout)), "lane_in": float(qin[m].sum()/qin.sum())}
cases = {}
for c in (5, 20):
    for r_ in (0, .25, 1, 3): cases[f"c{c}_r{r_}"] = slab(c, r_)
for r_ in (0, 1): cases[f"half_depth_c20_r{r_}"] = slab(20, r_, depth=.5)
R["zoned"] = cases

# ---- 3. Milk and steam
M = 200*1.03*3.93*55/1000                       # kJ, 200 ml from 5 to 60 C [P]
into_milk = 2257+4.19*(100-60); from_tank = 2257+4.19*80   # J/g steam delivered / J/g spent
steam_g = M*1000/into_milk
def steam_time(kW, reserve_kJ): # constant-rate drain of a metal heat reserve with the heater on
    return (steam_g*from_tank/1000-reserve_kJ)/kW
al = lambda kg, a, b: kg*.90*(b-a)              # kJ
R["milk"] = {"kJ": M, "steam_g": steam_g, "dilution_pct": 100*steam_g/206,
    "flash_1p8kW_s": steam_time(1.8, 0), "battery_kJ_1kg_Al_140_190C": al(1, 140, 190), "battery_plus_1p8kW_s": steam_time(1.8, al(1, 140, 190)),
    "battery_warmup_kJ": al(1, 20, 190), "battery_recharge_s": al(1, 140, 190)/1.8,
    "boiler_1L_reserve_g_130_to_115C": 1000*4.2*15/2200,
    "scale_g_per_year_6_milks_150ppm": 6*365*steam_g*150e-6}
shot = 58.3
R["heat_up_kJ"] = {"C2_brew_circuit": shot, "C2_with_steam_battery": shot+al(1, 20, 190),
    "double_boiler_example": .5*4.19*73+1.0*4.19*108+3.0*.45*90+4.0*.38*70}  # 0.5 l brew, 1 l steam, 3 kg vessels, 4 kg brass group [A]
R["latte_electric_kJ"] = {"useful": M+38*4.19*73/1000}
h, area = 2500, 0.015                            # stirred jug: W/m2K, m2 heated [A]
R["induction_jug"] = {f"{p}W": {"wall_above_milk_C": p/(h*area), "seconds": M*1000/p} for p in (500, 1000, 1500)}
# ---- 4. Contact time bookkeeping
R["shot_clock_s"] = {"wet": 10, "brew_36g_at_1p6": 36/1.6, "total": 10+36/1.6}

# ---- 5. Floating plate: a plate free to slide, whose holes cost pressure. The drop across it, d = a*Q^n, pushes it onto the bed,
#      so the top of the bed carries stress d and the bottom still carries the full inlet pressure Pt: Q = k*Qc*[F(Pt)-F(d)].
def plate_flow(k, Pt, d_ref, n=2., slides=True, q_ref=1.6):
    lo, hi = 0., 20.
    for _ in range(80):
        q = (lo+hi)/2; d = d_ref*(q/q_ref)**n
        f = k*QC*((F(Pt)-F(d)) if slides else F(Pt-d)) if d < Pt else 0.
        lo, hi = (q, hi) if f > q else (lo, q)
    return (lo+hi)/2
R["floating_plate_6bar"] = {}
for d_ref in (0, .5, 1, 2):
    for sl in (True, False):
        base = plate_flow(1, 6, d_ref, slides=sl)
        R["floating_plate_6bar"][f"drop{d_ref}bar_{'slides' if sl else 'fixed'}"] = {"flow_k1": base,
            "flow_rise_pct_if_puck_25pct_more_open": 100*(plate_flow(1.25, 6, d_ref, slides=sl)/base-1),
            "flow_rise_pct_if_puck_50pct_more_open": 100*(plate_flow(1.5, 6, d_ref, slides=sl)/base-1)}
# Flow-led machine (C1.0) on the same pucks: flow is held, the pressure moves instead.
def P_for(q, k): return PC*(1-(1-q/(QC*k))**.25) if q < QC*k else float("nan")
R["flow_led_pressure_for_1p6"] = {f"k{k}": P_for(1.6, k) for k in (1, 1.25, 1.5, 2)}

# ---- 6. Stir and press: one well-mixed stage at equilibrium, then the liquid is pressed out. Upper bound, not a taste claim.
#      S = soluble share of the dry dose; partition equal to 1 (no preference of solids for the grounds). Both [A].
def stir_press(dose, water, held, S=.28):
    sol = S*dose; c = sol/(water+sol); cup = water+sol-held*dose
    return {"cup_g": cup, "yield_pct": 100*c*cup/dose, "strength_pct": 100*c}
R["stir_press_18g_dose"] = {f"water{w}_held{h}": stir_press(18, w, h) for w in (45, 54, 63) for h in (.6, 1.0, 1.4)}
R["fines_diffusion_s"] = {f"{r}um": (r*1e-6)**2/(math.pi**2*D) for r, D in ((25, 1e-10), (50, 1e-10), (100, 1e-10), (200, 1e-10))}
R["mains_W"] = {"steam": 1800, "trim": 350, "motor_electronics": 60, "sum": 2210, "socket_230V_10A": 2300}

if "--check" in sys.argv:
    assert abs(Q(9)-1.8926) < 1e-3 and all(np.diff([Q(6, s) for s in np.linspace(0, 6, 20)]) < 0)
    assert abs(slab(1, 0)["total"]-5.8) < 1e-6 and abs(slab(1, 1)["total"]-2.9) < 1e-6      # uniform bed, exact answer
    assert all(abs(v["bal"]) < 1e-8 for v in cases.values())
    f, c = 3/58, 5; assert abs(slab(5, 0)["lane_out"]-f*c/(f*c+1-f)) < .01                   # matches C1.0 lane formula
    assert abs(plate_flow(1, 6, 0)-Q(6)) < 1e-6 and abs(P_for(Q(6), 1)-6) < 1e-9
    v = stir_press(18, 54, 1.0); assert abs(v["cup_g"]*v["strength_pct"]/18-v["yield_pct"]) < 1e-9
    print("PASS law, uniform slab, mass balance, parallel-lane limit")
Path(__file__).with_name("results.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
