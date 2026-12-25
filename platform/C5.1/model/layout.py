#!/usr/bin/env python3
"""C5.1: tank on the back, 3 litres. Where everything sits, to scale, and whether it fits and works. Run: python3 layout.py --check
mm. x: left to right seen from the front, y: front to back, z: up from the counter. Cup axis at x=32, y=95. Sizes are design choices or typical part sizes [A]."""
import json, math, sys
from pathlib import Path
W, D, H, CX, CY = (-72, 135), (0, 345), 335, 32, 95                                       # the tank hangs behind the case
B = lambda x0, y0, z0, x1, y1, z1: ("box", x0, y0, z0, x1, y1, z1)
C = lambda x, y, z0, z1, d: ("cyl", x, y, z0, z1, d)                                        # upright cylinder
P = {  # name: (shape, group, mass kg, note)
 "water tank":            (B(-70, 348, 110, 133, 428, 325), "water", 0.70, "hangs on the back, lifts straight up off a self-closing valve"),
 "piston belt housing":   (B(-68, 204, 34, -8, 330, 60), "piston", 0.35, "2:1 toothed belt"),
 "piston motor":          (B(-66.5, 272, 62, -9.5, 329, 138), "piston", 1.1, "NEMA 23 frame, stands beside the cylinder, not under it"),
 "piston screw housing":  (C(-38, 235, 60, 195, 56), "piston", 0.75, "ball screw 5 mm lead, nut and hollow rod, weep hole above the bearing"),
 "piston cylinder":       (C(-38, 235, 195, 292, 60), "piston", 0.70, "bore 44, stroke 75, outlet at the top so air leaves first"),
 "piston valve block":    (B(-68, 208, 293, -8, 262, 325), "piston", 0.30, "one-way inlet from the tank, valve to coffee, valve to steam"),
 "hot water can":         (C(32, 180, 244, 318, 62), "heat", 0.45, "95 ml, cold in at the bottom, hot out at the top"),
 "trim heater":           (C(84, 166, 250, 316, 26), "heat", 0.15, "350 W, last correction before the coffee"),
 "group body":            (C(CX, CY, 214, 260, 92), "group", 1.1, "heated, equalising plate and contact screen inside"),
 "group valve block":     (B(4, 66, 262, 60, 124, 300), "group", 0.35, "pressure sensor, relief valve, drain and air valve"),
 "steam block":           (B(22, 222, 206, 131, 332, 322), "steam", 1.55, "1 kg aluminium in 20 mm insulation"),
 "steam air pump":        (B(22, 224, 140, 90, 270, 182), "steam", 0.15, "air for milk foam"),
 "power box":             (B(22, 215, 18, 131, 332, 118), "power", 1.0, "24 V supply, heater switches, controller. Closed, all mains wiring inside"),
 "scale and drip tray":   (B(-66, 6, 14, 130, 178, 60), "tray", 0.9, "load cells under the tray"),
 "steam wand":            (C(120, 48, 86, 236, 10), "steam", 0.12, "outside the case, right of the cup"),
 "basket and handle ring":(C(CX, CY, 190, 214, 70), "group", 0.55, "58 mm, bottomless"),
}
FRAME = 3.2                                                                                  # case, frame, pipes, wiring, kg [E]
def box(s): return s[1:] if s[0] == "box" else (s[1]-s[5]/2, s[2]-s[5]/2, s[3], s[1]+s[5]/2, s[2]+s[5]/2, s[4])
def gap(a, b):
    """clear distance, 0 or less = clash"""
    A, Q = box(a), box(b); dz = max(A[2]-Q[5], Q[2]-A[5])
    if a[0] == b[0] == "cyl": h = math.hypot(a[1]-b[1], a[2]-b[2])-(a[5]+b[5])/2
    elif "cyl" in (a[0], b[0]):
        c, k = (a, Q) if a[0] == "cyl" else (b, A); dx, dy = max(k[0]-c[1], 0, c[1]-k[3]), max(k[1]-c[2], 0, c[2]-k[4]); h = math.hypot(dx, dy)-c[5]/2
    else:
        dx, dy = max(A[0]-Q[3], Q[0]-A[3]), max(A[1]-Q[4], Q[1]-A[4]); h = math.hypot(max(dx, 0), max(dy, 0)) or max(dx, dy)
    return max(h, dz) if min(h, dz) <= 0 else math.hypot(h, dz)
names = list(P); pairs = [(gap(P[a][0], P[b][0]), a, b) for i, a in enumerate(names) for b in names[i+1:]]
clash = [(round(g, 1), a, b) for g, a, b in pairs if g < 0]; tight = sorted((round(g, 1), a, b) for g, a, b in pairs if 0 <= g < 6)
outside = [n for n, (s, *_) in P.items() if n != 'water tank' and not (W[0] <= box(s)[0] and box(s)[3] <= W[1] and D[0] <= box(s)[1] and box(s)[4] <= D[1] and 0 <= box(s)[2] and box(s)[5] <= H)]
R = {"case_mm": {"width": W[1]-W[0], "depth": D[1]-D[0], "depth_with_tank": 428, "height": H}, "clashes": clash, "closer_than_6mm": tight, "outside_case": outside}

# ---- the piston as a pump
bore, stroke, lead = 44e-3, 75e-3, 5e-3; A = math.pi*bore**2/4; ml = A*stroke*1e6
head = 58.5e-3**2*math.pi/4*2e-3*1e6
R["water_per_drink_ml"] = {"cylinder": ml, "space above coffee (2 mm)": head, "kept by 18 g of coffee": 18*1.2, "in the cup": 40, "one espresso": head+21.6+40, "steam for 180 ml milk": 180*1.0*3.9*(60-5)/(2700-4.19*60)}
def loss(q, d, L, mu=1.0e-3, rho=1000):                                                      # smooth pipe, q ml/s, d mm, L mm
    q, d, L = q*1e-6, d*1e-3, L*1e-3; v = q/(math.pi*d*d/4); re = rho*v*d/mu; f = 64/re if re < 2300 else .316/re**.25; return f*L/d*rho*v*v/2+1.5*rho*v*v/2
R["suction"] = {"refill_ml_s": 12, "refill_full_s": ml/12, "refill_after_espresso_s": (head+61.6)/12, "pipe_loss_kPa": loss(12, 6, 330)/1e3, "one_way_valve_kPa": 3., "lift_when_tank_nearly_empty_kPa": 1000*9.81*(.305-.113)/1e3, "available_kPa": 100-2.3}
R["suction"]["needed_kPa"] = sum(R["suction"][k] for k in ("pipe_loss_kPa", "one_way_valve_kPa", "lift_when_tank_nearly_empty_kPa"))
R["suction"]["extra_motor_force_N"] = R["suction"]["needed_kPa"]*1e3*A
L = 520.                                                                                    # pipe from cylinder to group, mm
R["distance_costs"] = {"pipe_mm": L, "loss_brewing_2ml_s_kPa": loss(2, 4, L)/1e3, "loss_filling_8ml_s_kPa": loss(8, 4, L)/1e3, "brew_pressure_kPa": 600, "water_squeeze_at_6bar_ml": 4.6e-10*6e5*(ml+95+L*math.pi*4/1000)}
R["drive"] = {"force_N_9bar": 9e5*A, "motor_Nm_9bar_2to1": 9e5*A*lead/(2*math.pi*.9)/2/.95, "motor_rpm_fill_8ml_s": 8e-6/A/lead*60*2, "motor_rpm_refill": 12e-6/A/lead*60*2, "piston_mm_per_s_brewing": 2e-6/A*1e3}

# ---- where else could the piston go? Its length with folded drive, from the table
Lp = 325-34; face = 214
R["piston_places"] = {"length_mm": Lp, "upright above the coffee: machine height": face+46+Lp+10, "flat under the roof: machine height": 300+60+15, "upright behind (chosen): machine height": H}
t = box(P["water tank"][0]); R["tank_litres"] = (t[3]-t[0]-6)*(t[4]-t[1]-6)*(t[5]-t[2]-10)/1e6; R["milk_drinks_per_tank"] = R["tank_litres"]*1000/(67+16+45)   # 45 ml for rinsing and the drain [A]
R["tank_full_kg"] = R["tank_litres"]+.7; R["old_tank_litres"] = 1.75
m = sum(v[2] for v in P.values())+FRAME; cy = (sum(v[2]*(box(v[0])[1]+box(v[0])[4])/2 for v in P.values())+FRAME*180)/m
R["stability"] = {"mass_empty_kg": m, "centre_from_front_mm": cy, "handle_push_down_to_tip_N": m*9.81*(cy-15)/(15+115), "sideways_push_to_slide_N_rubber_feet": .8*m*9.81}
R["cup_height_mm"] = 190-60
R["coldest_to_hottest_mm"] = {"piston to steam block": gap(P["piston cylinder"][0], P["steam block"][0]), "power box to steam block": gap(P["power box"][0], P["steam block"][0])}
if __name__ == "__main__":
    if "--check" in sys.argv:
        assert not clash, clash; assert not outside, outside
        assert R["tank_litres"] > 2.8
        assert R["suction"]["needed_kPa"] < 20; assert R["water_per_drink_ml"]["one espresso"]+R["water_per_drink_ml"]["steam for 180 ml milk"] < ml
        assert R["stability"]["handle_push_down_to_tip_N"] > 100
        print("PASS nothing clashes, all inside the case, the piston can fill itself, does not tip at 100 N on the handle")
    R["parts"] = {n: {"shape": s[0], "mm": s[1:], "group": g, "kg": k, "note": t} for n, (s, g, k, t) in P.items()}
    Path(__file__).with_name("layout.json").write_text(json.dumps(R, indent=1)); print(json.dumps({k: v for k, v in R.items() if k != "parts"}, indent=1))
