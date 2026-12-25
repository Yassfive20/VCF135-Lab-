#!/usr/bin/env python3
"""C4.0: camera view of a bottomless basket, what it adds, and what the water group can change. Run: python3 see_and_wet.py --check (numpy)
[A] assumption. The fault test uses SIMULATED shots; it ranks sensor sets and does not predict field accuracy."""
import json, math, sys
from pathlib import Path
import numpy as np
rng = np.random.default_rng(5); R = {}; QC, PC = 1.90, 12.; F = lambda p: 1-(1-p/PC)**4; RB = 29.25; A = math.pi*RB**2   # mm, mm2

# ---- 1. Can a camera behind the cup see the underside? mm. Basket underside z=0 (150 above tray). Handle ring hides the near edge, cup hides from below,
#      a hanging cone of coffee hides what is behind it (base 12, tip 3, 25 long) [A].
def view(cams, ring=2., cup_h=65., cup_r=38., clearance=150., cone=True, n=4000):
    r, a = RB*np.sqrt(rng.random(n)), 2*math.pi*rng.random(n); P = np.c_[r*np.cos(a), r*np.sin(a), np.zeros(n)]; seen = np.zeros(n, bool); t = np.linspace(.001, .999, 500)[:, None, None]
    for c in cams:
        L = P+(np.array(c)-P)*t; rad = np.hypot(L[..., 0], L[..., 1]); z = L[..., 2]
        bad = ((rad > 31) & (rad < 36) & (z > -ring)).any(0) | ((rad < cup_r) & (z < -(clearance-cup_h))).any(0)
        if cone: bad |= ((z < -.5) & (z > -25) & (rad < 12-9*(-z)/25)).any(0)
        seen |= ~bad
    out = np.hypot(P[:, 0], P[:, 1]) > (12 if cone else 0)
    return float(100*seen[out].mean())
cam = lambda deg, x=95., z=-95.: (x*math.cos(math.radians(deg)), x*math.sin(math.radians(deg)), z)
R["view_pct_of_underside_outside_cone"] = {"one camera, usual 10 mm handle ring": view([cam(0)], ring=10), "one camera, 2 mm ring": view([cam(0)]),
  "two cameras at 35 deg each side, 2 mm ring": view([cam(-35), cam(35)]), "two cameras, 85 mm cup": view([cam(-35), cam(35)], cup_h=85), "two cameras, 110 mm mug": view([cam(-35), cam(35)], cup_h=110),
  "two cameras, first drops (no cone yet)": view([cam(-35), cam(35)], cone=False)}
d = math.dist(cam(0), (0, 0, 0)); R["optics"] = {"distance_mm": d, "elevation_deg": math.degrees(math.atan(1)), "px_per_mm_1600px_60deg": 1600/(2*d*math.tan(math.radians(30))), "clearance_mm": 150}

# ---- 2. Pressure sees the sum, the camera sees the place. Lane of area share f, c times more permeable, from the start of the shot
R["lane"] = {f"{int(100*f)}pct_area_x{c}": {"total_flow_change_pct": 100*f*(c-1), "local_flow_vs_neighbours": c, "share_of_water_pct": 100*f*c/(1+f*(c-1)), "looks_like_grind_coarser_by_clicks_of_12pct": math.log(1+f*(c-1))/.12} for f, c in ((.01, 10), (.02, 5), (.05, 5), (.05, 3))}

# ---- 3. Name the cause: C3.0 let every channel start suddenly, which flattered pressure. Here half are there from the first second.
names = ["well made", "dose low", "grind too coarse", "grind too fine", "channel"]
def shots(n):
    y = rng.integers(0, 5, n); m = 18+rng.normal(0, .4, n); lk = rng.normal(0, .10, n); step = rng.normal(.10, .08, n); hot = rng.normal(0, .25, n)
    m = np.where(y == 1, 18-rng.uniform(2, 4, n), m)
    lk = lk+np.where(y == 2, np.log(rng.uniform(1.4, 2.2, n)), 0)+np.where(y == 3, np.log(rng.uniform(.45, .7, n)), 0)
    f, c = rng.uniform(.01, .06, n), rng.uniform(3, 10, n); g = np.log(1+f*(c-1)); start = rng.random(n) < .5; ch = y == 4
    lk = lk+np.where(ch & start, g, 0); step = step+np.where(ch & ~start, g, 0)
    seen = rng.random(n) < .9                                             # the camera misses 1 channel in 10 [A]
    hot = hot+np.where(ch & seen, .6*np.log(c), 0)                         # brightest zone against the median, blurred by joining streams [A]
    k = np.exp(lk)*18/m
    return np.c_[np.log(k)+rng.normal(0, .03, n), step+rng.normal(0, .03, n), m+rng.normal(0, .35, n), hot], y
def test(cols, n=40000):
    X, y = shots(n); Z, w = shots(n); X, Z = X[:, cols], Z[:, cols]; s = []
    for q in range(5):
        D = X[y == q]; C = np.atleast_2d(np.cov(D.T)); E = Z-D.mean(0); s.append(-.5*np.einsum("ij,jk,ik->i", E, np.linalg.inv(C), E)-.5*np.linalg.slogdet(C)[1])
    p = np.argmax(s, 0)
    return {"right_cause_pct": 100*float(np.mean(p == w)), "channels_found_pct": 100*float(np.mean(p[w == 4] == 4)), "false_channel_alarm_pct": 100*float(np.mean(p[w != 4] == 4)), "channel_called_coarse_or_fine_pct": 100*float(np.mean(np.isin(p[w == 4], (2, 3))))}
R["name_the_cause"] = {"pressure, piston and scale": test([0, 1, 2]), "plus camera from below": test([0, 1, 2, 3])}

# ---- 4. Water group. Until the space above the coffee is flooded, the first place wetted has a head start of up to the filling time.
R["fill_head_start_s"] = {f"{h}mm_{q}ml_s": h*A/1000/q for h in (1, 2, 5, 8) for q in (2, 5, 8)}
mu = 3.1e-4
R["after_flooding"] = {"pressure_difference_across_2mm_water_gap_Pa": 3*mu*2e-6/(math.pi*(2e-3)**3)*1.0,          # uniform outflow, 2 ml/s, 6muQ/(pi h^3)*1/2
  "across_1p7mm_contact_screen_Pa": mu*2e-6/(4*math.pi*1e-10*1.7e-3), "brew_pressure_Pa": 6e5}                       # screen permeability 1e-10 m2 [A]
hole = lambda n, dia, q: .5*965*(q*1e-6/(n*math.pi*(dia*1e-3)**2/4)/.62)**2                                         # orifice Cd .62
# At low flow, surface tension (4s/d) beats the hole's own resistance: only some holes run, which is why ordinary screens make a few streams.
R["manifold"] = {f"{n}x{dia}mm_at_{q}ml_s": {"hole_drop_Pa": hole(n, dia, q), "surface_tension_Pa": 4*.06/(dia*1e-3), "jet_m_s": q*1e-6/(n*math.pi*(dia*1e-3)**2/4)} for n, dia, q in ((120, .4, 2), (120, .4, 8), (120, .25, 2), (120, .25, 8))}
R["rim"] = {"outer_4mm_share_of_area_pct": 100*(1-(25.25/RB)**2), "screen_55mm_leaves_uncovered_pct": 100*(1-(27.5/RB)**2)}
# Ribes 2021 (one machine, few shots): puck zones centre 0-18, middle 18-25, outside 25-29 mm
R["training"] = {"shots": 640, "coffee_kg": 640*.018, "days_at_40": 16}

if "--check" in sys.argv:
    a = R["name_the_cause"]; assert a["plus camera from below"]["channels_found_pct"] > a["pressure, piston and scale"]["channels_found_pct"]
    assert abs(R["lane"]["5pct_area_x5"]["share_of_water_pct"]-20.83) < .1                      # C1.0 value
    assert R["after_flooding"]["across_1p7mm_contact_screen_Pa"] < 6e3
    print("PASS lane formula, camera adds information, pressure even after flooding")
Path(__file__).with_name("results.json").write_text(json.dumps(R, indent=1)); print(json.dumps(R, indent=1))
