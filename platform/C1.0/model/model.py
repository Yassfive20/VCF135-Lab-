#!/usr/bin/env python3
"""Clean-sheet espresso platform, first-principles sizing. Revision C1.0.

Run: python3 model.py           writes results.json and prints a summary (needs numpy)
     python3 model.py --check   also runs the assertions

Every input is tagged  [M] measured by a cited source,  [P] physical property,
[A] assumption to be replaced by a rig measurement. No result here is a machine measurement.
"""
import itertools, json, math, sys
from pathlib import Path
import numpy as np

CP = 4.19          # J/gK water [P]
R = {}

# ---------------------------------------------------------------- 1. What moves the cup
# Schmieder et al., Foods 2023, 12, 2871, Table 2. TDS mass in cup (g), 20 g dose [M]
#  exp: (flow ml/s, grind, degC, TDS at 1:1, 1:2, 1:3)
S = {1:(1.0,1.7,87.3,3.20,4.10,4.35), 2:(2.8,1.7,88.2,2.87,3.81,4.12), 3:(1.9,1.4,88.5,2.81,3.65,3.91),
     4:(2.0,2.0,88.6,2.98,3.92,4.22), 5:(1.9,1.7,79.2,2.99,3.96,4.29), 6:(1.9,1.7,96.7,3.05,4.01,4.31),
     7:(1.9,1.7,88.3,2.92,3.88,4.19), 8:(1.0,1.4,78.8,3.15,3.84,3.99), 9:(0.9,1.4,96.2,3.22,4.18,4.46),
     10:(1.0,2.0,78.7,2.92,3.72,3.94), 11:(0.9,2.0,96.1,3.19,4.11,4.38), 12:(2.7,1.4,79.8,2.67,3.53,3.81),
     13:(2.7,1.4,97.1,2.89,3.83,4.13), 14:(2.9,2.0,79.1,2.75,3.68,3.99), 15:(2.8,2.0,96.4,2.93,3.88,4.19)}
DOSE = 20.0
ey = lambda g: 100*g/DOSE
def corner(pairs):                      # mean effect over factorial corners, extraction-yield points at 1:2
    return float(np.mean([ey(S[b][4]-S[a][4]) for a, b in pairs]))
R["levers_EY_points"] = {
    "ratio_1to1_to_1to3": float(np.mean([ey(v[5]-v[3]) for v in S.values()])),
    "temperature_80_to_96C": corner([(8,9),(10,11),(12,13),(14,15)]),
    "temperature_axis_only": ey(S[6][4]-S[5][4]),
    "flow_1_to_2p8": corner([(8,12),(9,13),(10,14),(11,15)]),
    "grind_1p4_to_2p0": corner([(8,10),(9,11),(12,14),(13,15)]),
}
c0, lam = 0.24827, 17.47261             # c(m)=c0 exp(-m/lam), centre point, Table A1 [M]
def dEY_mass(m, dm): return ey(c0*lam*(math.exp(-m/lam)-math.exp(-(m+dm)/lam)))
L = R["levers_EY_points"]
R["realistic_error_EY_points"] = {
    "stop_5g_late_at_40g": dEY_mass(40, 5),
    "temp_2C_wrong": abs(L["temperature_80_to_96C"])*2/17.4,
    "flow_0p3_wrong": abs(L["flow_1_to_2p8"])*0.3/1.8,
}
# strength (TDS %) moves far more than yield when the stop is late
cup = lambda m: 100*c0*lam*(1-math.exp(-m/lam))/m
R["strength_40g_vs_45g_pct"] = [cup(40), cup(45)]

# ---------------------------------------------------------------- 2. Pressure is a weak handle
QC, PC = 1.90, 12.0                     # Waszkiewicz et al. 2026: 18.5 g, 58 mm, +/-0.15 g/s, +/-3 bar [M, fitted]
flow = lambda p, qc=QC: qc*(1-(1-np.clip(p/PC,0,1))**4)        # their Eq. 16, factored
pres = lambda q, qc=QC: PC*(1-(1-min(q/qc,1))**0.25)
R["flow_at_bar"] = {str(p): float(flow(p)) for p in (1,2,3,4,5,6,7,8,9,10)}
R["flow_6bar_over_9bar"] = float(flow(6)/flow(9))
R["bar_needed_for_1p6_gps"] = float(pres(1.6))
R["flow_change_per_bar_pct"] = {str(p): float(100*(flow(p+.5)-flow(p-.5))/flow(p)) for p in (2,4,6,9)}
rng = np.random.default_rng(7)
qc = np.exp(rng.normal(math.log(QC), 0.10, 20000))             # 10 % puck-to-puck scatter [A]
t9 = 36/flow(9, qc); qset = 1.6; tq = 36/np.minimum(qset, flow(9, qc))
R["contact_time_sd_s"] = {"fixed_9bar": float(t9.std()), "flow_led_9bar_cap": float(tq.std()),
                          "share_hitting_cap": float((flow(9,qc) < qset).mean())}
f, c = 0.05, 5.0                        # weak lane: 5 % of area, 5x permeability [A]
R["channel_share_of_water"] = f*c/(f*c+1-f)

# ---------------------------------------------------------------- 3. Piston sizing
bore, stroke, lead, eff = 44e-3, 75e-3, 5e-3, 0.90             # [A] design choice, ball screw
A = math.pi*bore**2/4
torque = lambda bar: bar*1e5*A*lead/(2*math.pi*eff)
rpm = lambda mls: mls*1e-6/A/lead*60
R["piston"] = {"swept_ml": A*stroke*1e6, "force_N_9bar": 9e5*A, "force_N_12bar": 12e5*A,
    "torque_Nm_9bar": torque(9), "torque_Nm_12bar": torque(12),
    "rpm_brew_2mls": rpm(2), "rpm_fill_8mls": rpm(8),
    "hydraulic_W_9bar_2mls": 9e5*2e-6, "ul_per_full_step_200": A*lead/200*1e9,
    "refill_s_at_12mls": A*stroke*1e6/12,
    "seal_travel_km_30k_shots": 30000*2*stroke/1000,
    "force_N_per_bar": 1e5*A}
ulka = {0:650,2:520,4:420,6:350,7:330,8:300,10:210,12:140,14:60,15:0}  # E5, ml/min, pump data sheet [M]
u9 = float(np.interp(9, list(ulka), list(ulka.values())))
R["vibe_pump_E5"] = {"mls_9bar": u9/60, "ul_per_stroke_9bar_50Hz": u9/60/50*1000,
    "duty_for_1p6_mls_at_9bar": 1.6/(u9/60)}
R["meter_ul_per_pulse"] = 1e6/1925      # Digmesa 1925 pulses/l variant [M]

# ---------------------------------------------------------------- 4. Heat
R["heat"] = {"W_per_mls": CP*73, "W_brew_2mls": CP*73*2, "W_fill_7mls": CP*73*7,
             "kJ_per_80ml_shot": CP*73*80/1000}
DT = 0.02
def sched(t): return 7.0 if t < 5 else 0.5 if t < 10 else 2.0 if t < 30 else 0.0
class Heater:
    """Plug-flow cells, each in contact with its share of a metal wall."""
    def __init__(s, ml, cells, wall, UA, T0, Tw=None, stirred=False):
        s.stirred = stirred                                     # True: cells are mixed tanks in series
        s.m = ml/cells; s.T = np.full(cells, T0); s.W = np.full(cells, T0 if Tw is None else Tw)
        s.cw = wall/cells; s.ua = UA/cells; s.acc = 0.0; s.out = T0
    def step(s, q, P, Tin):
        if s.stirred:
            s.T = s.T + q*DT/s.m*(np.concatenate(([Tin], s.T[:-1]))-s.T)
        else: s.acc += q*DT
        while s.acc >= s.m:
            s.acc -= s.m; s.out = s.T[-1]; s.T[1:] = s.T[:-1].copy(); s.T[0] = Tin
        k = s.ua*DT; h = k*(s.W-s.T)/(1+k/s.cw+k/(s.m*CP))      # implicit pair exchange
        s.T = s.T + h/(s.m*CP); s.W = s.W - h/s.cw + P*DT/len(s.W)/s.cw
        return s.T[-1]
def score(tr):
    t, q, T = map(np.array, zip(*tr)); brew = t >= 10
    rms = lambda m: float(np.sqrt((q[m]*(T[m]-93)**2).sum()/q[m].sum()))
    return {"rms_all_C": rms(q > 0), "rms_brew_C": rms(brew), "min_C": float(T.min()), "max_C": float(T.max())}
def thermoblock(setp, kp, ki):          # compact aluminium block, PI on block temperature [A]
    H = Heater(12, 12, 0.8*900, 60, setp); I = 0; tr = []
    for i in range(int(30/DT)):
        q = sched(i*DT); e = setp-H.W.mean(); P = kp*e+I
        if 0 < P < 1400: I += ki*e*DT
        tr.append((i*DT, q, H.step(q, min(max(P,0),1400), 20)))
    return tr
def inline(preview, kp, ki, ff=1):      # low-mass flow heater, 2.2 kW mains limit, no stored heat [A]
    H = Heater(8, 16, 40, 80, 93); I = 0; s = 93; tr = []
    for i in range(int(30/DT)):
        q = sched(i*DT); s += (H.T[-1]-s)*DT/0.5; e = 93-s
        P = ff*sched(i*DT+preview)*CP*73+kp*e+I
        if 0 < P < 2200: I += ki*e*DT
        tr.append((i*DT, q, H.step(q, min(max(P,0),2200), 20)))
    return tr
def store_trim(preview, kp, ki, during=False, tanks=0):
    """95 ml store charged to 91 C before the shot, then a 350 W trim heater [A].
    during=True keeps heating the store along its whole length while brewing: a rejected variant."""
    A_, B = Heater(95, tanks or 40, 0.45*500, 110, 91, stirred=bool(tanks)), Heater(5, 10, 20, 45, 93); I = 0; s = 93; tr = []
    for i in range(int(30/DT)):
        q = sched(i*DT); a = A_.step(q, min(q*CP*71, 1200) if during else 0, 20)
        s += (B.T[-1]-s)*DT/0.5; e = 93-s; P = sched(i*DT+preview)*CP*(93-a)+kp*e+I
        if 0 < P < 350: I += ki*e*DT
        tr.append((i*DT, q, B.step(q, min(max(P,0),350), a)))
    return tr
# Every architecture gets a grid search on its own knobs, scored on the same number.
def tune(fn, *grid):
    return min((fn(*g) for g in itertools.product(*grid)), key=lambda tr: score(tr)["rms_all_C"])
runs = {"thermoblock": tune(thermoblock, (93,95,97,99,101), (10,40,120), (0,1,5)),
        "inline_feedback": tune(lambda kp,ki: inline(0,kp,ki,0), (3,6,12,25), (.5,2,6)),
        "inline_feedforward": tune(inline, (0,.2,.5,.8), (0,3,8), (0,1,3)),
        "store_plus_trim": tune(store_trim, (0,.2,.5), (0,3,8), (0,1,3))}
R["thermal"] = {k: score(v) for k, v in runs.items()}
R["thermal"]["REJECTED_store_heated_during_shot"] = score(store_trim(.2, 3, 1, True))
for n_ in (1, 3, 6):                       # stress: a badly stratified store behaves like few mixed tanks
    R["thermal"][f"store_plus_trim_mixed_{n_}_tanks"] = score(tune(lambda *g: store_trim(*g, False, n_), (0,.2,.5), (0,3,8), (0,1,3)))
R["thermal_traces"] = {k: [[round(t,1), round(T,2)] for t, q, T in v[::25]] for k, v in runs.items()}
R["warmup_kJ"] = {"store_95ml_0p45kg_steel_0p35kg_group": (95*CP+450*.5+350*.5)*73/1000,
                  "E61_4kg_brass_plus_1p2l_boiler_2kg_copper": (4000*.38+1200*CP+2000*.385)*73/1000}
R["warmup_kJ"]["store_seconds_at_1800W"] = R["warmup_kJ"]["store_95ml_0p45kg_steel_0p35kg_group"]/1.8

# Puck as a cold sponge: water parcels equilibrate with 18 g of coffee at 22 C
N, dose, hold = 60, 18.0, 1.1           # 1.43 J/gK dry coffee [M, informal]; 1.1 g/g held water [A]
def puck(Tin=93.):
    cs = dose*1.43/N; dm = dose*hold/N; Tb = np.full(N, 22.); filled = np.zeros(N, bool); out = []; bed = []
    for k in range(int(70/dm)):
        T = Tb.copy(); inflow = np.concatenate(([Tin], Tb[:-1])); wet = np.concatenate(([True], filled[:-1]))
        if filled[-1]: out.append(T[-1])
        for j in range(N):
            if wet[j]: Tb[j] = (cs*T[j]+dm*CP*inflow[j])/(cs+dm*CP)
        filled |= wet; bed.append(Tb.mean())
    return np.array(out), np.array(bed), dm
out, bed, dm = puck()
R["puck_thermal"] = {"first_drop_C": float(out[0]), "at_3g_C": float(out[int(3/dm)]), "at_6g_C": float(out[int(6/dm)]),
    "at_10g_C": float(out[int(10/dm)]), "energy_kJ": dose*1.43*71/1000}

# ---------------------------------------------------------------- 5. Yield without a scale
# cup = pushed - headspace fill - water kept by puck ; one-sigma, g [A]
R["yield_from_piston_sd_g"] = math.sqrt(0.3**2 + 0.5**2 + (18*0.06)**2)

# ---------------------------------------------------------------- 5b. Group and retrofit
puckA = math.pi*58.5e-3**2/4; nh, dh = 90, 0.5e-3               # 90 holes of 0.5 mm, 1.5 mm gallery [A]
vj = 7e-6/(nh*math.pi*dh**2/4); vg = 7e-6/(2*math.pi*10e-3*1.5e-3); rho = 965
R["group"] = {"hydraulic_load_N_9bar": 9e5*puckA, "tamp_20kg_N": 20*9.81, "jet_mps": vj,
    "orifice_Pa": .5*rho*(vj/.6)**2, "gallery_Pa": .5*rho*vg**2}
R["group"]["orifice_to_gallery"] = R["group"]["orifice_Pa"]/R["group"]["gallery_Pa"]
e5 = lambda p: float(np.interp(p, list(ulka), list(ulka.values())))/60
R["virtual_flow_meter_E5"] = {f"{p}bar": {"full_mls": e5(p), "error_pct_for_0p3bar": 100*abs(e5(p+.3)-e5(p-.3))/2/e5(p)} for p in (3,6,9)}
R["ripple_note_ul_per_stroke_6bar"] = e5(6)/50*1000

# ---------------------------------------------------------------- 6. Shot-to-shot learning
def learn(policy, n=4000, tol=0.12):
    r = np.random.default_rng(11); shots = []
    for _ in range(n):
        b = 0.06*math.exp(r.normal(0, .35)); off = r.normal(0, .35); g = 0
        x = np.array([0., .06]); P = np.diag([.35**2, .02**2])
        for k in range(1, 13):
            y = off+b*g+r.normal(0, .07)                       # puck scatter
            if abs(y) < tol: break
            if policy == "one_click": g -= int(np.sign(y))*(2 if abs(y) > .3 else 1)
            else:
                H = np.array([1., g]); z = y+r.normal(0, .03); S_ = H@P@H+.07**2+.03**2
                K = P@H/S_; x = x+K*(z-H@x); P = P-np.outer(K, H@P); g = int(round(-x[0]/max(x[1], .02)))
        shots.append(k)
    return {"median": float(np.median(shots)), "p90": float(np.percentile(shots, 90))}
R["shots_to_dial_in_simulated"] = {"time_and_guess": learn("one_click"), "machine_advice": learn("kalman")}

if "--check" in sys.argv:
    assert abs(float(flow(9))-1.8926) < 1e-3 and abs(float(pres(flow(5)))-5) < 1e-6
    assert abs(sum(1 for _ in S)-15) == 0
    m = c0*lam*(1-math.exp(-40/lam)); assert abs(m-S[7][4]) < .05     # kinetics reproduce the table
    H = Heater(10, 20, 50, 50, 20)                                    # energy balance, closed heater
    for _ in range(500): H.step(0, 100, 20)
    assert abs((H.T.sum()*H.m*CP+H.W.sum()*H.cw)-20*(10*CP+50)-100*500*DT) < 1e-6
    H = Heater(10, 5, 50, 200, 20, stirred=True)
    for _ in range(20000): H.step(2, 300, 20)
    assert abs((H.T[-1]-20)-300/(2*CP)) < .5
    a, b = (R["thermal"][k]["rms_all_C"] for k in ("store_plus_trim", "store_plus_trim_mixed_1_tanks")); assert a < b
    H = Heater(10, 20, 50, 200, 20)                                   # steady through-flow gives P = q cp dT
    for _ in range(20000): H.step(2, 300, 20)
    assert abs((H.T[-1]-20)-300/(2*CP)) < .5
    assert R["thermal"]["REJECTED_store_heated_during_shot"]["max_C"] > 100   # why the store is charged before, not during
    print("PASS kinetics, flow inversion, energy balance, steady state")
Path(__file__).with_name("results.json").write_text(json.dumps(R, indent=1))
print(json.dumps({k: v for k, v in R.items() if k != "thermal_traces"}, indent=1))
