#!/usr/bin/env python3
"""C6.0 part 4: hand sizing of a full-width basket floor at 9 bar. Beam formulas, stainless 304, yield 215 MPa. To be confirmed in the 3D model. Run: python3 floor.py --check"""
import json, math, sys
from pathlib import Path
q, D, Y = .9, 58., 215.                                                    # MPa, mm, MPa. Worst case: full pressure on the floor, no help from wall friction
def grid(t, span, hole, pitch): return q*span**2/(2*t**2)/((pitch-hole)/pitch)     # strip held at the ribs, stress raised by the metal the holes remove
def rib(b, h, gap): return q*gap*D**2/8/(b*h**2/6)                         # rib across the full width, resting on its ends (ignores help from the grid)
O = {"load_kN": q*math.pi*D**2/4/1e3}
for n, (t, hole, pitch, b, h, gap) in {"grid 1.5 mm on ribs 2.5 x 8 mm": (1.5, 2., 3., 2.5, 8., 10.), "grid 1.5 mm on ribs 2.5 x 12 mm": (1.5, 2., 3., 2.5, 12., 10.)}.items():
    g, r = grid(t, gap, hole, pitch), rib(b, h, gap); O[n] = {"grid_MPa": g, "rib_MPa": r, "safety_grid": Y/g, "safety_rib": Y/r, "floor_blocked_by_ribs_pct": 100*b/gap}
if "--check" in sys.argv: c = O["grid 1.5 mm on ribs 2.5 x 12 mm"]; assert min(c["safety_grid"], c["safety_rib"]) > 3; print("PASS safety factor above 3 by hand calculation")
Path(__file__).with_name("floor.json").write_text(json.dumps(O, indent=1)); print(json.dumps(O, indent=1))
