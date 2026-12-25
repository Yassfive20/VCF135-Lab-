# Espresso machine from first principles, C2.0

25 December 2026. Concept, nothing built. Builds on [C1.0](../C1.0/README.md); where they differ, this file wins. Calculations: `python3 model/active_puck.py --check`, output in `model/results.json`.
Tags: **M** measured by the cited source, **C** calculated here, **A** assumption, **E** my estimate.

## 1. What was wrong with C1.0

C1.0 compared existing parts and chose well among them. It kept the packed puck, the shower screen and the portafilter without questioning them, treated milk as a module to be named later, and left a screen in the electronics. C2.0 questions the brewing principle, designs the milk side and removes the screen.

## 2. The shot is about 30 seconds

|Phase|Time|What happens|
|---|---|---|
|Wetting|0–10 s|Fill the space, soak the coffee at 1–2 bar|
|Brewing|10–32 s|36 g at 1.6 g/s, 22.5 s (C)|
|Total|about 32 s||

The "10 seconds" in C1.0 was the wetting phase, and separately the piston refill after the shot. Neither is the extraction time.

Goal: **reach a chosen extraction, not the maximum.** Trade guidance is 18–22 % of the dry coffee dissolved; beyond it, bitterness and dryness usually grow. That range is convention, not espresso taste science: the peer-reviewed sensory work I found is on [drip coffee](https://pmc.ncbi.nlm.nih.gov/articles/PMC7536440/). A refractometer reads strength (dissolved solids in the cup). Extraction = strength × cup weight ÷ dose, so the reading means little without both weights.

## 3. Why the industry uses pumps and double boilers

|Choice|Why it made sense|Does it hold in a home?|
|---|---|---|
|Pump instead of piston|Lever pistons came first. The [1961 Faema E61](https://en.wikipedia.org/wiki/E-61) moved to an electric pump: no arm work, no limit on volume, cup after cup. Vibration pumps then became small and cheap|No. A home makes one shot at a time, and motors with exact position control are now ordinary parts|
|Two boilers|Coffee wants about 93 °C, steam wants 120 °C or more, and a café needs both at once, all day. Stored hot water covers peaks a wall socket cannot|Partly. A home needs both for one or two drinks, then nothing for hours|
|Heavy brass group|Steadies temperature with simple thermostats|No, with fast sensors and a heater that knows the flow in advance|

Motor pistons already exist: [Meticulous](https://techcrunch.com/2025/01/07/meticulous-shows-off-its-smart-espresso-machine-at-ces-2025) sells one, with milk handled by a separate product. A piston alone is therefore not our novelty.

## 4. Three ways to brew, one rig

Physics asks for: enough wet surface, water at the right heat, contact time, every grain treated alike, then clean separation. A packed puck is one answer.

**A. Packed puck, flow-led (C1.0).** Flow control already absorbs most grind error: a puck 50 % too open still runs at 1.6 g/s, at 2.2 bar instead of 4.4 (C). It cannot cure uneven areas.

**B. New in C2.0: floating plate.** A plate rests on the coffee, free to slide. Its small holes cost about 1 bar. If the coffee is too open, more water flows, the drop across the plate grows and the plate squeezes harder.
- Whole puck 25 % too open: flow rises 14 % instead of 25 %. Same plate fixed in place: 20 % (C).
- Price: flow at 6 bar falls from 1.78 to 1.36 g/s, so about the same shot needs more pressure (C).
- Holes that each resist also starve a channel from above, but water crosses inside the puck. For a lane 20 times more open through the full depth, its share falls from 52 % to 29 %. For one 5 times more open, only 21 % to 17 % (C). **Helpful, not a cure.**
- A rigid plate answers the average puck. Separate sliding segments would answer each zone, at a cost in seals and cleaning. Rig only.
- The law was fitted to water pressure, not to a plate pushing on the coffee (A). The rig must check this first.
- A motor-driven squeeze was considered: 1.5 bar, 400 N, cuts flow 40 % (C). Not selected. With flow already controlled it adds a second motor for an unproven gain.

**C. New in C2.0: stir and press.** No packed puck during brewing. Coffee and hot water are mixed, held about 20 s, then a plate presses the liquid out through the basket. Grains suspended in water have no channels. During pressing, liquid carries grains towards any weak spot, which tends to level the cake.
- One mixed stage at equilibrium, 18 g coffee, 45 g water, 28 % soluble (A): 32 g cup at 17.9 % extraction with 1.0 g liquid held per gram of coffee, 39 g at 22 % with 0.6. Strength 10.1 % in both (C). These are **upper bounds**.
- Everything depends on pressing the cake dry, on fines not blocking the basket, and on whether it still tastes and looks like espresso. Unknown. Cleaning a stirrer is a real drawback.
- The same cold piston can drive the plate by water pressure, so the rig is shared.

**Decision:** A is the baseline product. B is the preferred upgrade. C is the challenger. Tests choose, not this document.

## 5. Heat and milk

Two separate jobs, both sized for a home.

- **Coffee:** a shot-sized can charged before the shot plus a 350 W trim heater at the group (C1.0, unchanged).
- **Steam, new in C2.0:** a 1 kg aluminium block kept at 190 °C with a stainless tube cast inside. A small pump meters water in and it leaves as steam. It is a deliberately oversized thermocoil, not a new invention.

|Check|Result|
|---|---|
|200 ml milk, 5 to 60 °C|45 kJ, 18 g of steam, 9 % added water (C)|
|Heater alone, 1.8 kW|26 s at best (C)|
|Block cooling 190 to 140 °C|Adds 45 kJ, so the nozzle sets the speed, not the heater (C). Target 25 s (E)|
|Recovery to the next jug|25 s at 1.8 kW (C)|
|Steam and shot together|1,800 + 350 + 60 W = 2.2 kW, fits a 10 A, 230 V socket (C)|
|Heat to store at start|Coffee side 58 kJ, both 211 kJ, example double boiler about 830 kJ (C, masses assumed, losses ignored)|
|Scale|About 6 g a year at 6 milks a day and 150 mg/l hardness (C), hence a removable block|

**Better than a double boiler at:** start-up time, standby energy, size, fresh water, repair. **Worse at:** many milk drinks in a row. **Not shown:** better taste.

Milk texture: steam gives heat and swirl, a small air pump gives air, a sensor at the wand tip stops at temperature. Separate control of air is what lets a beginner get fine foam. Commercial machines [already do this](https://www.manualslib.com/manual/2434218/Astoria-1gr.html?page=21). Steam dryness from a once-through block is the main risk.

Rejected: induction jug with whisk (45 s at 1 kW, but no steam texture); steam boiler (stores far more than a home uses); passing current through the water (depends on local water, electrode wear).

## 6. No screen. A machine with hands and a needle, and a phone

- **On the machine:** a lever (coffee), a lever (steam), a cup-size dial, one needle, one light. During a shot the needle shows too slow, good, too fast. Afterwards it rests on **finer, good or coarser**. A beginner needs nothing else.
- **On the phone:** recipes, beans, curves, history, one plain instruction per shot, maintenance, updates.
- The machine brews fully without the phone. The phone may send recipes and warm-up. It may not start a shot or steam: someone must be present, with the handle locked in and a cup in place. The current [IEC 60335-1 connected-appliance rules](https://www.ul.com/insights/cybersecurity-requirements-connected-appliances) also give local controls priority. The coffee-machine part of the standard has not been read.
- Bluetooth beside the machine, Wi-Fi away from it. No account needed to brew. Local data by default.

**Camera, changed from C1.0:** beginners do need to be told what is wrong, and a camera can help. The phone already has a good one. It reads the bean bag, photographs the coffee before and after, and films below an open basket. Pressure and flow remain the main diagnosis, because a channel inside the puck may never show on the surface. A mounting point is reserved in the machine. A built-in camera is added only if photos measurably improve the advice.

|Machine sees|Phone says|
|---|---|
|Little resistance from the start|Grind 2 clicks finer|
|Extra water to fill the basket|You were about 2 g short. Weigh 18 g|
|Resistance drops suddenly|Water broke through. Stir the grounds with a needle, then tamp level|
|Flow and weight right, taste reported sour|Next cup: 5 g more water. Same grind|

## 7. Decisions

|No.|Decision|
|---|---|
|C21|Target a chosen extraction in a shot of about 30 s, never the maximum|
|C22|Test A, B and C on one rig. Product baseline stays A until B or C wins|
|C23|Steam: heat-storing block, metered water, separate air, tip temperature sensor|
|C24|No screen. Levers, dial, needle, light. Replaces the screen in C16|
|C25|Phone for recipes, data and teaching. Never required, never starts a shot|
|C26|Phone camera in version one, mount reserved inside. Changes C13|

## 8. Tests added

|Gate|Pass|Otherwise|
|---|---|---|
|G3b Floating plate|Against the plain screen on the same deliberately bad pucks: spread in extraction down by a third|Plain floating screen|
|G3c Stir and press|18 % or more extracted, under 40 s, no blockage in 50 brews, and not below A in blind tasting|Drop it|
|G6 Milk|200 ml from 5 to 60 °C in 30 s or less, three in a row, beginners judged equal to a double boiler|Small steam boiler|
|G7 Beginner|10 beginners, no phone, only the needle: good shot by the fourth attempt for 8 of 10|Rework the panel|

Cheapest first step: C can be tried by hand on a manual lever press with a stirred basket before any motor is bought. Keep pressure within that press's rating.

## 9. Is this the best possible?

Not proven, and I would not claim it. Borrowed: motor piston, inline trim heater, thermocoil steam, air-assisted wand, phone app. Possibly new, not found in a limited search: stir-and-press at espresso strength, and a needle that ends on the grind correction. **Corrected after C3.0:** the self-squeezing plate is not new, see pending application [CN120529852A](https://patents.google.com/patent/CN120529852A/en).

**Patent warning, new.** [US 12,042,087](https://patents.google.com/patent/US12042087B2/en) (Sanremo, listed as active) claims, in short: setting the water amount from target weight, dose and extraction percent, setting average flow from that and the shot time, then changing the flow as puck permeability changes. That is close to our in-shot loop. Related: US 11,006,779 and US 11,839,326. [US 10,758,076](https://patents.google.com/patent/US10758076B2/en) concerns coffee compression in bean-to-cup units and its claims were not read. An attorney should see these before any product work.

## 10. Not covered

CAD, schematics, updated cost, water treatment, wand hygiene, stirrer design, app design beyond the principle.
