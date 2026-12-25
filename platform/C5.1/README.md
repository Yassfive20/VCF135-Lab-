# Espresso machine C5.1: a 3 litre tank on the back

25 December 2026. Concept, nothing built. Changes [C5.0](../C5.0/README.md) only where listed; everything else there stands. 3D model: <https://claude.ai/artifact/BnJSNYBi7ht16ep14kniFv>. Layout and checks: `python3 model/layout.py --check`.
Tags: **C** calculated, **A** assumption, **E** my estimate.

|Item|C5.0|C5.1|
|---|---|---|
|Tank|1.7 l, beside the head|**New: 3.0 l, on the back** (C)|
|Milk drinks per filling|13|**23**, at 128 ml each: 67 coffee, 16 steam, 45 rinsing and drain (A)|
|Width|270 mm|**207 mm**|
|Cup|Off centre|**In the centre**|
|Depth|345 mm|**428 mm** with the tank, without the handle|
|Height|335 mm|335 mm|

**C48** replaces C46. The tank hangs outside the case and lifts straight up off a self-closing valve. Moving it freed 63 mm of width. No internal part had to move.

**New: does the piston still fill itself?** Yes. The tank now sits lower than the cylinder inlet, so the piston must lift the water up to 192 mm. It needs 5.2 kPa of suction out of 98 available (C). The one-way valve must hold its water between shots, otherwise air enters. Added to gate G1: after 24 h standing, the first stroke brings water, not air.

## The price of a tank on the back

|Problem|Answer|
|---|---|
|Under a wall cabinet there is no height to lift the tank out|**Accepted.** Pull the machine forward, then lift the tank straight up along two rails, as on many compact machines. Keeps the machine narrow and the mechanism simple|
|You cannot see the water level from the front|**New: low water sensor.** The light warns, and the phone says how many drinks are left|
|The tank covers the back vents|Vents move to the sides and below the tank, where the mains cable also leaves|
|Warm water next to the steam block goes stale faster|Air gap and insulation. Water temperature after 2 h of use to be measured, target under 30 °C (A)|
|3.7 kg hanging on the back when full|Sits on a ledge of the base frame, not on the sheet metal|

About 197 N of downward push on the handle is needed to tip the machine with an empty tank (C). A full tank makes it steadier.

Open: water filter in the tank. Feet that grip while the handle is locked in, yet let about 17 kg slide forward.
