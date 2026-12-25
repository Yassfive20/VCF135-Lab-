# Espresso machine C4.0: watch the coffee from below, wet it evenly from above

> **Superseded in part by [C5.0](../C5.0/README.md):** the camera leaves the product and stays on the test rig. Its added value during and between shots was assessed there. The water group is unchanged.

25 December 2026. Concept, nothing built. Builds on C1.0 to [C3.0](../C3.0/README.md); where they differ, this file wins. Calculations: `python3 model/see_and_wet.py --check`.
Tags: **C** calculated here, **A** assumption, **E** my estimate, **S** simulated: ranks designs, does not predict field accuracy.

## 1. Changes

|Item|C3.0|C4.0|
|---|---|---|
|Camera|Looked down at the tray for roast and clumps|**Changed: looks up at the underside of an open (bottomless) basket, automatically, every shot**|
|Work for the user|Rest the handle for a photo|**None.** The scale still weighs the dose|
|Motor-driven plate|Selected for the rig|**Dropped.** No evidence that it helps|
|Water group|Unchanged since C1.0|**New: flow-equalising plate plus a contact screen to the basket wall**|
|Roast and species|Read by camera|**Changed: entered once per bag**, and used to judge what good flow looks like|

**Correction to C3.0.** It said the camera barely improves diagnosis. That was wrong for two reasons: the camera pointed the wrong way, and the simulation assumed that every channel starts suddenly.

## 2. Is a pressing plate worth it? The evidence says no

|Question|What was found|Strength|
|---|---|---|
|Does pressing harder before the shot matter?|[Kuhn et al. 2017](https://doi.org/10.1016/j.jfoodeng.2017.03.002): tamping pressure had no detectable effect on extraction, while particle size did (from the abstract, not the full paper)|Peer-reviewed|
|Does pressing during the shot help?|No published test found. One pending patent application|None|
|Does the water already press?|At 9 bar it loads the puck with about 2.4 kN, twelve times a 20 kg tamp (C)|Physics|
|Does a simple screen resting on the coffee help?|[Ribes 2021](https://decentespresso.com/doc/wdt_radial_uniformity/wdt_radial_uniformity.pdf): without it the outer 30 % of the coffee was extracted only two-thirds as much as the centre. With it, extraction was more even and rose from 21–22 % to 24 %|One tester, one machine, few shots, hosted by a machine maker|
|Does less empty space above the coffee help?|[Ribes 2019](https://decentespresso.com/docs/evaluating_what_michaels_spacer_and_various_shower_screens_do_to_coffee): more even pucks and better taste scores, but slightly lower extraction. [Buckman 2023, in Gagné](https://fast.decentespresso.com/f/0/gagne_espresso_shower_screens.pdf): 3.4 % higher extraction, relative, with one dark roast, no better repeatability|Mixed|

A passive part costing a few euros has direct evidence. A motor, screw and hot moving seal costing €25–35 has none. The motor goes.

## 3. The water group

**What it can do.** Once the space above the coffee is full of water, pressure is equal everywhere to about 300 Pa out of 600,000 (C). From then on the group cannot steer the water: the puck decides. So the group matters in the first seconds, at the rim, and by not digging holes.

|Problem|Cause|Answer|
|---|---|---|
|A few streams instead of rain|In 0.4 mm holes at 2 ml/s, surface tension (600 Pa) beats the hole's resistance (22 Pa), so only some holes run (C). [Decent](https://decentespresso.com/blog/how_we_measured_espresso_shower_screen_water_distribution_and_improved_it) measured the same behaviour|**120 holes of 0.25 mm.** At 8 ml/s they resist 2.3 kPa against 1.0 kPa of surface tension (C), so all of them run|
|One area is wetted first|It gets a head start for as long as the space takes to fill|**2 mm space filled at 8 ml/s: under 1 s.** With 5 mm at 2 ml/s it is nearly 7 s (C)|
|Drops merge, jets dig|Free fall onto dry coffee|**Contact screen**: a 1.7 mm layered steel mesh resting on the coffee. Water spreads sideways inside it|
|Dry rim|A 55 mm screen leaves 12 % of the surface uncovered (C)|**Screen reaches the basket wall**, 0.3 mm gap|
|Trapped air|Air above the coffee is compressed and pushed through it|**New: the drain valve vents air at the start**, then closes when water arrives|
|Surface damage at shot end|Backflow|Retract, then drain slowly (C1.0)|

After the fast fill: soak at 1–2 bar, then a ramp to the chosen flow, normally 4–6 bar. The contact screen lifts out with two fingers and goes under the tap. Risk: Gagné warns that a puck swelling against a rigid screen can flow unevenly. The test must therefore compare resting contact with a 2 mm gap.

## 4. The camera

**Why it is needed (C).** A soft spot of 2 % of the area, five times more open, raises total flow by only 8 %. Pressure reads that as a grind a fraction of a click too coarse. Seen from below, that spot runs five times stronger than its neighbours.

|Sensors, simulated faults (S)|Right cause|Channels found|False alarms|
|---|---:|---:|---:|
|Pressure, piston, scale|86 %|60 %|6 %|
|**Plus camera from below**|**96 %**|**89 %**|**1 %**|

Assumes that half the channels exist from the first second and that the camera misses one in ten.

**Placement (C).** Two small cameras behind flat windows in the back panel, 35° left and right of centre, 95 mm from the cup axis and 55 mm above the tray, looking up at 45°.

|View of the underside|Visible|
|---|---:|
|One camera, normal 10 mm handle ring|77 %|
|One camera, our 2 mm ring|87 %|
|**Two cameras, 2 mm ring, cups up to 85 mm**|**99 %**|
|Two cameras, 110 mm mug|80 %|

So the machine ships with its own open handle with a low ring, 150 mm above the tray. About 10 pixels per millimetre. A light beside each camera. The software checks a printed mark to know when a window is dirty. A small removable clear guard catches spray while learning.

**What it reads.** The picture is flattened into a round map of 24 zones: 3 rings, 8 directions. For each zone: when it first gets wet, how strongly it runs, when it turns pale.

|Pattern|Likely cause|Phone says|
|---|---|---|
|All zones within about 2 s, even colour|Good|Nothing to fix|
|One side first|Tilted or uneven coffee|Water ran through the left side first. Level the coffee before tamping|
|Rim first|Gap at the wall|Water ran around the edge. Spread the coffee to the wall|
|Spots, different each time|Clumps|Water broke through in 2 places. Stir the grounds|
|**Same spot in shot after shot**|**Basket or screen, not the user**|Same spot three times. Clean the basket and screen|
|Even but fast and pale|Grind too coarse|Grind finer|

**What machine learning is for.** Timing and brightness per zone need no learning. A small model then combines the zone maps with pressure, flow and weight, because foam, spray and merging streams confuse simple rules. Output: channel or not, where, when, and how sure. Below a set confidence it says nothing.

**How it learns what is true.** Nobody can label channels reliably by watching. So the rig makes them on purpose.
1. Seeded faults with known position: needle hole, one side loose, gap at the wall, clumps, wrong grind.
2. After some shots the puck is cut into zones and the coffee left in each is measured, as Ribes did. That gives real extraction per zone.
3. First set: 640 shots, about 11.5 kg of coffee, 16 days at 40 a day (E).
4. Tested on coffees it has never seen, not just on new shots of known ones.

**Arabica, Robusta and roast.** Robusta usually gives more foam and [larger bubbles](https://link.springer.com/article/10.1007/s11483-011-9220-5), so the same picture means different things. The model is told the species and roast, entered once per bag, and then builds a reference from your own well-made shots of that bag. Guessing the species from the flow may be possible. I found no proof, and the bag already says it.

**Limits.** It sees where coffee leaves the puck, not the path inside. A channel that closes before the bottom stays hidden. It cannot judge taste. A channel cannot be repaired mid-shot: the machine lowers the flow, marks the shot, and does not learn the recipe from it.

**Who else does this.** [BaristaTwin](https://baristatwin.com/) offers a phone app in beta that analyses filmed shots, with no published accuracy. [US 7,673,555](https://patents.google.com/patent/US7673555B2/en) measures coffee flow with a camera at a transparent outlet (claims and status not read). I found no machine with this built in, from a limited search.

## 5. What the user does

Weigh the filled handle on the tray, lock it, pull the lever. Everything else is automatic. Then one tap: sour, right or bitter.

## 6. Decisions

|No.|Decision|
|---|---|
|C34|No motor plate, no built-in tamping. Closes C29|
|C35|Group: equalising plate, contact screen to the wall, 2 mm space, fast fill, air vent|
|C36|Two cameras looking up at an open basket. Replaces C31|
|C37|Rules first, small model second, silent when unsure|
|C38|Training truth from seeded faults and cut pucks, never from opinion|
|C39|Species and roast entered once per bag|

Parts against C3.0: plate drive −€25–35, second camera and window +€8–12, group plate and screen +€8–12 (E, no quotes). Slightly cheaper overall.

## 7. Tests

|Gate|Pass|Otherwise|
|---|---|---|
|G3 Group|30 shots each: contact, 2 mm gap, standard screen. Rim at least 90 % of centre extraction, from cut pucks|Best of the three|
|G8 Camera|On unseen coffees: 9 of 10 seeded channels found, under 5 % false alarms, right zone or its neighbour 8 times in 10|Pressure and scale only, and no claim about position|
|G9 Usefulness|10 beginners: half as many channelled shots after 10 cups as without the advice|Keep the picture, drop the advice|

**Start here:** a camera, a light, a pressure sensor and a bottomless handle on an existing machine can collect the first shots before any of our hardware exists.

## 8. Not covered

CAD, schematics, window heating and cleaning, where the model runs (machine or phone), updated total cost.
