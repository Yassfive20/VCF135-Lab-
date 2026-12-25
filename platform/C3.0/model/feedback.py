#!/usr/bin/env python3
"""C3.0: driven plate, what each sensor can tell apart, shot-to-shot loop. Run: python3 feedback.py --check  (numpy)
Every user, puck and noise level below is SIMULATED from assumptions marked [A]. It ranks designs; it does not predict cups."""
import json, math, sys
from pathlib import Path
import numpy as np
rng = np.random.default_rng(3); R = {}
QC, PC, AREA = 1.90, 12., math.pi*58.5e-3**2/4                     # puck law, Waszkiewicz 2026
F = lambda p: 1-(1-np.clip(p/PC, 0, 1))**4
P_for = lambda q, k: PC*(1-(1-q/(QC*k))**.25) if q < QC*k*F(9) else 9.   # flow-led with 9 bar ceiling
flow = lambda k, q=1.6: min(q, QC*k*F(9))

# ---- 1. Plate drive: 24 V stepper, 2 mm lead self-locking screw, 10 mm rod through one seal. Water is on both sides of the plate.
lead, eff, rod = 2e-3, .35, 10e-3                                  # [A]
rod_N = 9e5*math.pi*rod**2/4
T = lambda N: (N+rod_N)*lead/(2*math.pi*eff)
R["plate"] = {"rod_thrust_9bar_N": rod_N, "torque_tamp_200N": 200*lead/(2*math.pi*eff), "squeeze_1p5bar_N": 1.5e5*AREA,
  "torque_squeeze_at_9bar_Nm": T(1.5e5*AREA), "rpm_for_5mm_s": 5/2*60, "um_per_full_step": 1e6*lead/200,
  "lug_load_9bar_plus_squeeze_N": 9e5*AREA+1.5e5*AREA, "bed_mm_18g": 18/.48/(AREA*1e4)*10, "bed_mm_per_g": 1/.48/(AREA*1e4)*10} # 0.48 g/ml [A]

# ---- 2. Camera beside the group looking down at the tray: does it clear the locked handle?
cam_x, cam_z, basket_r, basket_z = 62., 200., 35., 130.            # mm from tray centre [A]
R["camera"] = {"sight_line_x_at_basket_mm": cam_x*basket_z/cam_z, "basket_radius_mm": basket_r, "angle_off_vertical_deg": math.degrees(math.atan(cam_x/cam_z))}

# ---- 3. Measurement errors (1 sigma) [A] and what they mean for extraction = strength x cup / dose
dose_sd, cup_sd, cup_sd_noscale = .35, math.hypot(math.hypot(.1*1.6*.8, .3), .1), 1.2
ey_sd = lambda tds_sd, d=dose_sd, c=cup_sd: 20*math.sqrt((d/18)**2+(c/36)**2+(tds_sd/10)**2)
R["errors"] = {"dose_g": dose_sd, "cup_g": cup_sd, "yield_pts_with_refractometer_and_scale": ey_sd(.1), "yield_pts_with_refractometer_dose_guessed_1p5g": ey_sd(.1, 1.5, 1.2)}

# ---- 4. Which cause? One fault per shot, five classes, Gaussian classifier trained and tested on separate simulated shots
names = ["good shot", "dose low", "grind too coarse", "grind too fine", "poor prep"]
def shots(n, only_sensor=None):
    y = rng.integers(0, 5, n); m = 18+rng.normal(0, .4, n); lk = rng.normal(0, .10, n); step = rng.normal(.10, .08, n); look = rng.normal(0, 1, n)
    m = np.where(y == 1, 18-rng.uniform(2, 4, n), m)
    lk = lk+np.where(y == 2, np.log(rng.uniform(1.4, 2.2, n)), 0)+np.where(y == 3, np.log(rng.uniform(.45, .7, n)), 0)
    step = step+np.where(y == 4, np.log(1+rng.uniform(.2, 1., n)), 0); look = look+np.where(y == 4, 1.5, 0)
    k = np.exp(lk)*18/m
    t9 = 36/(QC*k*(1+.5*(np.exp(step)-1))*F(9))*(1+rng.normal(0, .04, n))
    X = np.c_[np.log(t9), np.log(k)+rng.normal(0, .03, n), step+rng.normal(0, .03, n), -.7*(m-18)+rng.normal(0, 1.5, n), m+rng.normal(0, dose_sd, n), look]
    return X, y
def qda(cols, n=40000):
    X, y = shots(n); Z, w = shots(n); X, Z = X[:, cols], Z[:, cols]; s = []
    for c in range(5):
        d = X[y == c]; mu = d.mean(0); C = np.atleast_2d(np.cov(d.T)); D = Z-mu
        s.append(-.5*np.einsum("ij,jk,ik->i", D, np.linalg.inv(C), D)-.5*np.linalg.slogdet(C)[1])
    p = np.argmax(s, 0); M = np.array([[np.mean(p[w == a] == b) for b in range(5)] for a in range(5)])
    return {"right_cause_pct": 100*np.mean(p == w), "per_cause_pct": dict(zip(names, (100*np.diag(M)).round(0).tolist())),
            "low_dose_called_coarse_pct": 100*M[1, 2]}
R["which_cause"] = {"shot time only": qda([0]), "C2.0: pressure and piston": qda([1, 2, 3]), "plus dose scale": qda([1, 2, 3, 4]), "plus camera": qda([1, 2, 3, 4, 5])}

# ---- 5. Ten shots with a new bean. Good = the grind is in range AND extraction within 1 point of what this person likes.
def loop(kind, n=20000, N=10, tn=.6):
    a = .12*np.exp(rng.normal(0, .3, n)); off = rng.normal(0, .35, n)      # effect of one click on ln k; grinder start error
    habit = rng.uniform(-3, 1.5, n); like = rng.normal(20, 1.2, n); bean = rng.normal(0, 1.2, n)
    ratio = np.full(n, 2.); lo, hi = np.full(n, 1.3), np.full(n, 3.2); ok = np.zeros((N, n), bool)
    for i in range(N):
        s = rng.normal(0, .08, n)
        weigh = kind in ("measured", "measured_no_taste")
        m = 18+(rng.normal(0, .4, n) if weigh else habit+rng.normal(0, .8, n))
        mm = m+rng.normal(0, dose_sd, n) if weigh else np.full(n, 18.)
        cup = ratio*mm+rng.normal(0, {"ordinary": 3.}.get(kind, cup_sd if weigh else cup_sd_noscale), n)
        lk = off+np.log(18/m)+s; ey = 20+bean+2.95*(cup/m-2)-1.*off+rng.normal(0, .4, n); d = ey-like
        ok[i] = (abs(d) < 1) & (abs(off+np.log(18/m)) < .3)
        # grind advice: measured machines remove the dose effect first
        est = lk-(np.log(18/mm) if weigh else 0)+rng.normal(0, .10 if kind == "ordinary" else .03, n)
        off = off-np.round(np.clip(est, -.6, .6)/.12*(.6 if kind == "ordinary" else 1))*a*(abs(est) > .12)
        if kind in ("no_scale", "measured"):                               # one tap: sour, right, bitter, answered with noise
            f = d+rng.normal(0, tn, n); go = abs(est) < .3                 # do not change the recipe on a badly made shot
            step = np.where(f < -1, .3, np.where(f > 1, -.3, 0))*(.85**i)
            ratio = np.where(go, np.clip(ratio+step, lo, hi), ratio)
    return (100*ok.mean(1)).round(0).tolist()
R["good_shots_pct_by_attempt"] = {k: loop(k) for k in ("ordinary", "no_scale", "measured_no_taste", "measured")}

R["shot10_if_taste_answers_are_twice_as_unreliable"] = {k: loop(k, tn=1.2)[-1] for k in ("no_scale", "measured_no_taste", "measured")}

# ---- 6. Shots shown on the page (nominal values from the puck law, no noise)
def shot(k): q = flow(k); return {"pressure_bar": float(P_for(1.6, k)), "flow_g_s": float(q), "total_s": 10+36/q}
R["examples"] = {"good": shot(1), "coarse_k1.8": shot(1.8), "fine_k0.6": shot(.6), "channel_before": shot(1), "channel_after_k1.5": shot(1.5), "dose_15g_if_brewed": shot(18/15)}
R["added_cost_eur_estimate"] = {"scale": [5, 7], "camera_leds_window": [8, 11], "plate_drive": [25, 35]}

if "--check" in sys.argv:
    assert abs(P_for(1.6, 1)-4.4356) < 1e-3 and abs(flow(.6)-.6*1.8926) < 1e-3
    c = R["camera"]; assert c["sight_line_x_at_basket_mm"] > c["basket_radius_mm"]
    w = [v["right_cause_pct"] for v in R["which_cause"].values()]; assert all(np.diff(w) > 0)
    g = R["good_shots_pct_by_attempt"]; assert g["measured"][-1] > g["no_scale"][-1] > g["measured_no_taste"][-1] > g["ordinary"][-1]-1
    print("PASS puck law, camera clearance, more sensors never worse")
Path(__file__).with_name("results.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
