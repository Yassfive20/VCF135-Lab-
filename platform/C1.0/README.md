# Clean-sheet espresso platform · design basis C1.0

25 December 2026. Concept stage. No hardware exists, nothing here is released for build. Separate track from the VCF125 retrofit (P-series). Decisions are numbered C01 onward so they never collide with D01–D29.

**Conclusion.** Push cold water with a motor-driven piston, heat it in a small can that is charged before the shot, correct it with a small fast heater at the group, and keep the whole circuit short enough that the machine can work out what the puck is doing from one pressure sensor and the piston position. Spend on flow control, stopping accurately and even wetting. Do not spend on heavy brass, tenth-of-a-degree stability or an on-board TDS claim.

Illustrated version with a puck simulator: [page/index.html](page/index.html).

Tags: **M** measured in a cited source, **C** calculated in [model.py](model/model.py), **A** assumption, **E** my estimate. Run `python3 model/model.py --check` (needs numpy).

## 1 · What the machine controls

The machine delivers water with a flow, a temperature and a total amount over time, spread over the puck. Pressure is the puck's answer: for a given puck, choosing the flow fixes the pressure and the reverse. There is one hydraulic lever, not two.

Size of each lever, recomputed from the raw 15-point experiment of [Schmieder 2023, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10418593/), 20 g dose, one coffee, flow-controlled:

|Lever|Range tested|Change in extraction yield|
|---|---|---:|
|Amount of water through the puck|1:1 to 1:3|+5.9 points|
|Temperature|80 to 96 °C|+1.5 points (corner points), +0.25 (axis points only)|
|Flow|1.0 to 2.8 ml/s|−1.2 points (corner), −1.5 (axis)|
|Grind, flow held constant|1.4 to 2.0 on an E65S|about 0 (corner points), +1.4 (axis points only)|

- Stopping 5 g late at 40 g shifts yield 0.55 points and strength from 9.7 % to 8.9 % TDS. Being 2 °C wrong shifts yield about 0.18 points. **C**
- Grind matters on ordinary machines mainly because it sets the flow. Hold the flow and its remaining effect on yield is small and inconsistent within this range. Very fine grinding still causes uneven flow ([Cameron 2020](https://doi.org/10.1016/j.matt.2019.12.019)).
- Limits: extraction mass is not taste. In drip coffee at equal strength and yield, 87 to 93 °C made [no appreciable sensory difference](https://www.nature.com/articles/s41598-020-73341-4). Not shown for espresso.

Outside the machine's control: dose, grind, distribution, roast, water. The machine can detect the first three and say so.

## 2 · Pressure is the weak handle

[Waszkiewicz 2026](https://arxiv.org/abs/2512.21528) (18.5 g, 58 mm, 60 shots, 1 to 12 bar) finds flow saturates with pressure because the wet puck compresses. Their fitted law reduces to Q = 1.90·[1 − (1 − P/12)⁴] g/s, with ±0.15 g/s and ±3 bar on the constants. One coffee and grind.

- 6 bar gives 94 % of the flow at 9 bar. At 9 bar one extra bar changes flow by 0.5 %. **C**
- 1.6 g/s needs about 4.4 bar. **C**
- With 10 % puck-to-puck scatter, a fixed 9 bar machine varies 36 g contact time by ±1.9 s, a flow-led one by ±0.3 s, touching the pressure ceiling in 5 % of shots. **C/A**
- Above the plateau, flow control is also ill-conditioned: ask for more than the puck can pass and pressure runs to the limit.

**C01** Flow-led with a pressure ceiling. Normal working range 3 to 7 bar, ceiling adjustable to 9, structural design 12, mechanical relief below 14. A 9 bar constant mode stays available.

A channel is not cured by either mode. A weak lane of 5 % of the area with five times the permeability takes 21 % of the water at any pressure. **C** Flow control only stops the pressure from continuing to drive it. Prevention happens during wetting.

## 3 · Water delivery

|Option|Strength|Weakness|Verdict|
|---|---|---|---|
|Vibration pump (EP5 class)|Cheapest, proven, enough authority|85 µl strokes at 9 bar, flow depends on pressure, mains-specific, noise|Fallback|
|Rotary vane with bypass|Smooth, plumbable|Large, flow unknown without a meter|No|
|Magnetic gear pump|Smooth, continuous, compact|Slips with pressure, needs meter or map, dear|No|
|Heated piston over the puck|Direct, simple path|Hot seal and hot drive, heavy hot cylinder|No|
|**Cold piston, ball screw, 24 V**|Position is the flow meter, reverses, quiet, one global motor|One shot per stroke, needs refill, air must be purged|**Selected, subject to gate G4**|

**C02** Bore 44 mm, stroke 75 mm, 114 ml. **A** 9 bar needs 1.37 kN and 1.2 N·m through a 5 mm ball screw, 12 bar 1.6 N·m. Brewing at 2 ml/s is 16 rpm, filling at 8 ml/s is 63 rpm. **C** A NEMA 23 class motor with closed-loop drive covers this without a gearbox. One full step is 38 µl. A common turbine meter gives about [520 µl per pulse](https://www.daitron.com/documents/932-930x_Vxxxx_GB_24V_V01.pdf).

- Espresso needs under 2 W of hydraulic power. **C** The pump is a precision problem, not a power problem.
- A ball screw can be back-driven, so losing power should let pressure push the piston back. A trapezoidal screw would lock pressure in. Prove on the rig.
- Cold seal, no scale at the seal, 4.5 km of travel over 30,000 shots. **C**
- Before each session it presses against a closed valve. Lost volume reveals air, a tired seal or a leak.
- Refill takes about 10 s and overlaps with knocking out the puck. No continuous flow: hot water and steam come from the steam module.
- Yield without a scale: pushed volume minus fill and retained water, about ±1.2 g. **A** Verify at G4.

Honest caveat: there is no good evidence that pump type changes taste. The piston must earn its cost through repeatability and life.

## 4 · Heat

One ml/s from 20 to 93 °C takes 306 W, so filling the puck at 7 ml/s wants 2.1 kW and brewing only 0.6 kW. **C** Same flow schedule, each option tuned by the same search:

|Architecture (typical parameters, A)|RMS error whole shot|RMS while brewing|Lowest / highest|
|---|---:|---:|---:|
|Compact thermoblock|5.2 °C|0.8 °C|81 / 99|
|Low-mass inline, feedback only|23 °C|8.0 °C|47 / 101|
|Low-mass inline, knows the flow in advance|7.5 °C|1.6 °C|82 / 119|
|**Pre-charged can + trim heater**|**0.1 °C**|**0.1 °C**|**93 / 94**|
|Same, can fully mixed (worst case)|1.0 °C|0.7 °C|89 / 95|

- A tuned thermoblock is already good while brewing. Its fault is the cold fill. Being clear about this matters: the gain is a proper fill, fast warm-up and low mains draw, not a transformed cup.
- First version of this concept heated the can during the shot. The model showed the waiting water reaching 115 °C, so that variant is rejected and kept as a regression check.
- Brass is a slow filter. It resists disturbance and equally resists you. About 58 kJ warms this circuit against roughly 530 kJ for an E61 group and boiler. **C/A** That is about 32 s of heating at 1.8 kW before losses, against 20 to 40 minutes commonly quoted for an E61.
- The dry puck is a cold sponge. In plug flow the first 3 g leave near room temperature and full heat arrives after about 10 g. **C** No boiler fixes that. A hotter fill can.

**C03** 95 ml stainless can held at 91 °C, charged before the shot, off during it. 350 W trim heater at the group. Actively heated low-mass group. Target ±1 °C at the puck face. **C04** No brass mass for stability. **C05** Water under 100 °C in the brew circuit and vented to atmosphere at rest.

## 5 · Group

- **C06** 58 mm basket standard. No physics reason found to give up the ecosystem.
- **C07** Two-stage distribution: about 90 holes of 0.5 mm, then a fine mesh that kills the jets. Orifice loss is about 80 times the gallery loss, so every hole gets equal flow. **C**
- **C08** Small headspace with a floating screen resting lightly on the puck. It limits free water, shortens response and holds the surface during swelling. Unproven, test at G3.
- **C09** Flow through a wet puck never reverses mid-shot. In [Waszkiewicz 2026](https://arxiv.org/abs/2512.21528) switching the pump off and on after a 75 s brew raised flow each time, blamed on backflow through the three-way valve lifting and cracking the puck. A piston can reverse, so firmware must forbid it until the shot ends. Soak at 1 to 2 bar instead of a true pause. Whether a pause without backflow is harmful is untested.
- **C10** Basket holes stop short of the wall so the loose edge ring must drain inward. Test.
- **C11** At 9 bar water loads the puck with about 2.4 kN, 12 times a 20 kg tamp. **C** Tamp for flatness, not force. No auto-tamp needed.
- **C12** End of shot: piston retracts to near zero, then a normally open drain valve opens. Power loss vents the group.

## 6 · Sensing

|Sensor|Tells us|Est. cost E|Place|
|---|---|---:|---|
|Motor encoder|Flow and volume|€3|Ship|
|Motor current|Force, cross-check of pressure|€0|Ship|
|Group pressure sensor|Puck resistance R = P/Q|€8–15|Ship|
|3 temperature sensors|Can, trim outlet, inlet water|€3|Ship|
|Load cell under the tray|Dose, true cup mass|€6|Prosumer option|
|LED and photodiode at the spout|First drop, colour fading|€2|Trial at G4|
|Camera on a bottomless basket|Where channels form|€10|Rig only|
|Thermal camera|Uneven outflow|€40+|Rig only|
|Refractometer|TDS truth|lab|Rig only|

**C13** Use cameras and refractometer on the rig to teach the software what channels look like in the pressure and flow trace. Ship the cheap sensors and the trained model.

**C14** No TDS claim in version 1. Refractive index can be read through a prism without touching the coffee, but about 1 °C of error looks like 0.1 point of TDS, and crema, bubbles and film are unsolved. Conductivity is cheap and drifts with coffee and temperature. An [open project](https://hackaday.io/project/207334-open-coffee-tds-inline-refractometer) and a [commercial conductivity device](https://www.home-barista.com/knockbox/belka-portal-possibly-revolutionary-coffee-extraction-measurement-device-t96635.html) exist, neither with independent validation found. Leave space at the spout.

## 7 · Feedback loop

1. **Milliseconds, motion.** Position, force and trim heat. Heater knows the flow before it happens because the flow is commanded.
2. **During the shot, supervision, about 10 times a second.** Fill until pressure rises, soak, brew at set flow under the ceiling, taper, stop on predicted yield. A sudden fall in R reduces flow and marks the shot.
3. **Between shots, learning.** Two-parameter estimator per bean: where the grind is, and what one click does on this grinder.

In simulation the third loop reaches the target window in a median of 2 shots and 3 for 90 % of cases. Adjusting one or two clicks by shot time takes 3 and 7. **C/A** Simulated users and pucks, only evidence that the algorithm converges.

|Trace|Likely cause|Machine does|Tells the user|
|---|---|---|---|
|Fill volume above normal|Dose low|Keeps ratio on inferred dose|Add about n g|
|R low from the start|Grind coarse|Lowers flow for contact time|n clicks finer|
|R very high, ceiling reached|Grind too fine|Holds ceiling, accepts lower flow|n clicks coarser|
|R falls in a step|Channel|Lowers flow, does not chase|Check distribution, shot not used for learning|
|Repeated edge breakthrough|Prep or basket|Longer, gentler wetting|Rake edges, level|
|Good trace, user says sour|Under-extracted|More water first, then heat|Nothing to change|
|Good trace, user says bitter|Over-extracted|Less water first, then heat|Nothing to change|

Taste is one tap after the shot. It changes ratio first because ratio is the largest lever. One change per shot.

## 8 · Electronics

- **C15** Mains only inside one closed power module: 24 V supply, two heater switches, thermal cut-outs. Everything else is 24 V or below. The hard questions of the retrofit (unknown triac waveforms, authorisation guessed from the pump, isolation) disappear when we own the interface.
- **C16** Two processors. A motor-control microcontroller owns motion, heat and stop. A Wi-Fi module owns screen, history and updates. Loss of the second never affects a shot. The P4 review reproduced exactly this fault class: a 23 ms software gap trips the P3.1 loop, which shares its timing with the web server.
- **C17** Safety does not rely on software: relief valve, thermal cut-outs, normally open drain, hardware current limit.
- **C18** Resistive heaters switched in whole mains cycles. No phase cutting.
- Local first, open recipe format, no account needed.
- Check early: IEC 60335-2-15:2024, food-contact rules (EC 1935/2004), [standby rules (EU) 2023/826](https://eur-lex.europa.eu/eli/reg/2023/826/oj), radio and cybersecurity rules.

## 9 · Construction and life

- **C19** Four modules on a frame: water, heat, power, steam. Each comes out with one screwdriver in under 10 minutes.
- **C20** The water module is a manifold, a circuit board for water: valve, pressure sensor and relief sit on one block. Targets: 3 flexible pipes, 4 cables.
- What ends machines, and the answer: scale (cold precision parts, brew circuit under 100 °C, steam as a separate replaceable module), rubber (few standard-size seals, listed in the manual), heat on electronics (power module low and cold), unavailable parts (public drawings and part numbers). Target 15 years at 6 shots a day, about 33,000 shots.

Cost, my judgement at about 1,000 units, ±30 %, no quotes: piston €60–75, heat €35–50, group and portafilter €45–60, steam €35–45, electronics €40–55, body and tank €50–70, assembly and test €40–60. Total €305–415, so about €900–1,250 to the customer sold direct with VAT. The piston costs roughly €30–40 more than a vibration pump with meter, valve and power control.

## 10 · Gates

|Gate|Test|Pass|If it fails|
|---|---|---|---|
|G1 Piston|Cold water against needle valves|±0.1 bar hold, ±0.5 ml per 40 ml, pressure falls below 1 bar on power loss|Larger motor or gear pump|
|G2 Heat|Can + trim into a dummy puck|91 to 95 °C at the puck face from fill to stop, ready in 90 s|Tuned thermoblock with slower fill|
|G3 Group|Dyed water and camera, 30 pucks per screen design|Edge-to-centre breakthrough spread halved against a standard screen|Standard screen|
|G4 Coffee|Same beans and grinder, 30 shots each: piston rig, vibration pump with the same sensors, a stock machine|Piston halves shot-to-shot TDS spread **and** wins a blind triangle test|**Ship the vibration pump version** and keep everything else|
|G5 Learning|10 users, 3 beans|In window by shot 3 for 80 %|Advice only, no automation|

Rig work involves pressure, heat and mains. Mains heaters go through a qualified person. G1 uses 24 V and cold water only.

## 11 · Prior art

- Piston machines exist: [Meticulous](https://techcrunch.com/2025/01/07/meticulous-shows-off-its-smart-espresso-machine-at-ces-2025) (motorised piston, $1,350 pre-order reported). Hot and cold mixing: [Decent](https://decentespresso.com/docs/two_pumps_for_accurate_temperature).
- [US 12,575,694](https://patents.google.com/patent/US12575694B2/en) and [US 11,076,715](https://patents.google.com/patent/US11076715B1/en), Nuli Coffee, active in the US. Claim 1 of the first covers a pump, two inline heaters in series, a temperature sensor between them and a flow **estimated from that temperature** to drive the second heater. Our flow comes from the piston, not from temperature, which looks like a real difference. Google Patents marks one European filing withdrawn, the others need checking. This is not legal advice: get a patent attorney's opinion before spending on tooling.

## 12 · What carries back to the VCF125

1. A pressure sensor is the best single addition. The [E5 curve](https://cdn.shopify.com/s/files/1/0632/3673/5225/files/Pump_E_Family_Data_Sheet.pdf) gives flow at each pressure, so counted strokes × that curve is a virtual flow meter: 5.8 ml/s full drive at 6 bar, 4.3 at 9. A 0.3 bar error costs 2 to 5 %. **C** Valid only below the relief valve's opening pressure and after calibration. This disagrees with P3.1 and P4 D26, which drop the sensor.
2. Aim for 6 bar profiles rather than defending 9.
3. Avoid a zero-pressure pause: the three-way valve can pull water back through the puck.
4. Use a single-wall basket. With a dual-wall basket the outlet hole, not the coffee, sets the resistance and R means nothing.
5. The defects reproduced on branch `p4-design-review` are still in `firmware/lab/engine.h`.

## 13 · Not covered

Milk and steam performance, water treatment, industrial design, CAD, schematics, supplier quotes, grinder integration. The puck law comes from one coffee. The thermal models ignore losses, group metal and boiling.
