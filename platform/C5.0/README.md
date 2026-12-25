# Espresso machine C5.0: the camera has to earn its place, and the piston gets a real one

> **Superseded in part by [C5.1](../C5.1/README.md):** the tank moves to the back and grows from 1.7 to 3.0 litres, the machine becomes 207 mm wide.

25 December 2026. Concept, nothing built. Builds on C1.0 to [C4.0](../C4.0/README.md); where they differ, this file wins. 3D model: <https://claude.ai/artifact/BnJSNYBi7ht16ep14kniFv>.
Calculations: `python3 model/camera_value.py --check`, `model/loop_value.py`, `model/layout.py`, same option.
Tags: **C** calculated, **A** assumption, **E** my estimate, **S** simulated: ranks options, does not predict a real machine.

## 1. Decisions

|No.|Decision|Replaces|
|---|---|---|
|C40|**No camera in the machine.** It stays on the development rig, where it has to prove itself (gate G8)|C36, C37|
|C41|The piston holds the **flow**. Pressure follows the coffee, with 9 bar only as the ceiling|Confirms C1.0|
|C42|**A fine needle tool and a self-levelling tamper come in the box**|New|
|C43|Grind advice waits until two shots agree|New|
|C44|Piston stands upright **behind** the coffee, outlet at the top. Pipes carry the pressure|New, position was never defined|
|C45|**No pump.** The piston draws its own water from the tank, and also meters the water for steam|Removes the separate steam pump of C2.0|
|C46|Tank beside the head, slides out to the front|New|
|C47|**Espresso machine only.** No grinder, built in or connected. The user keeps their own|Closes the question left open in C1.0|

## 2. What is the camera worth?

### 2.1 During the shot: changing the pressure

The idea is right in direction: less pressure does help against an open channel. Coffee squeezes itself shut as pressure rises, an open hole does not, so the hole's share of the water falls when pressure falls. But no camera is needed. When a channel opens, resistance drops. A piston that holds the flow then **loses pressure by itself**, within the same second.

Weak spot of 3 % of the area, five times more open, that keeps growing (S):

|Control|Water through the weak spot|Extraction|
|---|---:|---:|
|Fixed 9 bar|25 %|18.1 %|
|Fixed 6 bar|18 %|18.6 %|
|**Piston holds the flow, no camera**|**14 %**|**19.0 %**|
|Same, camera cuts to 2 bar at 6 s|12 %|19.1 %|
|Same, camera raises to 9 bar at 6 s|22 %|18.3 %|
|No weak spot at all|0 %|19.5 %|

- Over 27 combinations of size, openness and growth, the piston gains 0.1 to 3.2 points of extraction over fixed 9 bar, median 0.8. **The camera adds 0.03 to 0.14 on top.** That is too small to taste or to measure at home (E).
- If the spot is loose coffee rather than an open hole, it obeys the same law as its neighbours and pressure cannot change the split at all (C).
- Raising pressure makes it worse. Stopping and restarting is also risky: [Waszkiewicz 2026](https://arxiv.org/html/2512.21528v1) found that repeated brewing raised the flow without dissolving more, and advises against pauses.
- What does recover extraction is more water: 12 g extra gives 20.2 %, but the cup drops from 9.5 to 7.8 % strength. A choice for the user, not a repair.

### 2.2 Between shots: better advice

A beginner's first 40 shots. A channel in 45 % of shots at the start, halved by the tools (A). Channels found: 60 % without and 89 % with camera, from C4.0 (S).

|In the box|Good shots of 40|Wrong grind changes caused by a channel|
|---|---:|---:|
|Nothing extra|22|4.1|
|Camera only|27|0.9|
|**Needle tool and level tamper (€6–9, E)**|**29**|**2.2**|
|Same, and advice waits for two agreeing shots|29|0.5|
|Tools and camera (camera set €25–35, E)|32|0.5|

The tools prevent the fault, the camera only reports it. The camera's extra 1 to 3 good shots depend on how much people learn from the message, which nobody has measured.

### 2.3 Evidence against trusting the picture

A [puck preparation test on a Decent machine](https://decentespresso.com/docs/which_puck_preparation_technique_is_best) compared how even the flow looked with measured extraction and taste. The look **did not always match either**. Small test, few shots, published by a machine maker. The same test found needle stirring more consistent than no stirring, and 0.4 mm needles better than 0.7 mm. I had not found this when I wrote C4.0.

### 2.4 Verdict

Dropped from the product: small gain, real cost, a window that gets splashed, a model that needs hundreds of training shots, and a picture that may not predict taste. What we lose is the exact **place** of a channel. The handle stays bottomless, so anyone who wants to look can.

It comes back if the rig shows one of these:
1. Adding the camera to pressure, flow and weight cuts the error in predicting measured extraction by at least a quarter.
2. Ten beginners with camera advice make at least 3 more good shots of 40 than ten with the tools alone.

## 3. What does the machine react to?

To both, for different jobs. There is **no separate flow meter: the piston is the flow meter.** Its position gives the water pushed in, in steps of 0.02 ml (C).

|Signal|Speed|Job|
|---|---|---|
|**Piston position**: water going in|Instant|**Steers.** The machine holds this flow|
|**Pressure**: how hard the coffee resists|Instant|**Diagnoses.** Grind, sudden channel|
|**Scale**: coffee coming out|About 1 s late, ±0.1 g/s (A)|**Decides the end**, and checks the piston's count|

The scale cannot steer. It reads nothing until the first drop, 5 to 10 s into the shot, and is a second late afterwards. The piston cannot decide the end alone, because it does not know how much water the coffee kept. That is why both are needed.

|When|Signal|What it tells|Who acts|
|---|---|---|---|
|Before|Weight of the filled handle|Dose too low or too high|Phone: add 1.5 g|
|First seconds|Water pushed before pressure rises|Low dose, large gaps|Machine keeps the soak going|
|During|Pressure needed to hold the flow|Grind too fine or too coarse for this coffee|Machine: pressure follows by itself, 9 bar at most|
|During|Sudden pressure fall|A channel opened|Machine: pressure falls. Shot marked, recipe does not learn from it|
|During|Water in minus coffee out|Water kept by the coffee. If it never settles: leak or air|Machine warns|
|End|Cup weight|Ratio reached|Machine stops|
|After|One tap: sour, right, bitter|Direction of the next recipe change|Phone changes one thing|
|After|Pressure over the last shots|How this grinder answers to one click|Phone: 3 clicks finer|
|Optional|Strength reading from your own meter|True extraction. In the test above, the best-tasting shots had the highest extraction|Phone|

Roast and species are entered once per bag (C39).

## 4. Where the piston goes

**The piston does not need to touch the group.** Pressure travels through water. Over 520 mm of 4 mm pipe the loss while brewing is 0.2 kPa of 600 (C). The water itself compresses by 0.06 ml.

|Place|Machine height|Problem|
|---|---:|---|
|Upright above the coffee, as in lever machines|561 mm|Does not fit under most kitchen cabinets, and heats the seal|
|Flat under the roof|375 mm|Air collects along the top of the cylinder and cannot leave|
|**Upright behind the coffee**|**335 mm**|None found. Outlet at the highest point, so air leaves first|

Cylinder: bore 44 mm, stroke 75 mm, 114 ml. The unit is 291 mm tall because the motor stands beside it with a 2:1 belt. In line it would be about 80 mm longer (E). The motor is not under the seal, and a weep hole shows a leak before it reaches the bearing.

### How it fills

Like a syringe. The motor pulls the piston down and water flows in from the tank through a one-way valve.

|Check|Value|
|---|---:|
|Suction needed when the tank is nearly empty|4 kPa of 98 available (C)|
|Extra force on the motor|6 N, against 1,370 N when pushing at 9 bar (C)|
|Refill after one espresso|5.6 s, while you knock out the coffee|
|Full refill|9.5 s|

### Path of the water

Tank → one-way valve → **cylinder** (cold) → bottom of the 95 ml hot can → top of the can → trim heater → group → coffee. Cold water pushes hot water ahead of it, so the piston and its seal stay cold.

One stroke covers a latte: 67 ml for the espresso (5 above the coffee, 22 kept by the coffee, 40 in the cup) and 16 ml as steam for 180 ml of milk. Together 83 of 114 ml (C). The steam water goes through a second valve on the same cylinder, one after the other, not at the same time.

## 5. Layout

270 mm wide, 345 deep without the handle, 335 high, about 13 kg empty (E, the 3D model is heavier and is being checked). Coordinates of 16 parts in `model/layout.json`. The check finds no clash and nothing outside the case (C).

|Place|Parts|
|---|---|
|Head|Group, pressure sensor, relief and drain valves, hot can, trim heater|
|Left of the head|Tank, 1.7 litres, slides out to the front. Open shelf underneath for tamper and cups|
|Back left|Piston, motor beside it. Cold|
|Back right, top|Steam block, insulated|
|Back right, bottom|Closed power box with all mains wiring, 88 mm below the hot part|
|Front bottom|Scale and drip tray. 130 mm free for cups|

It takes 180 N downward on the handle to tip it (C). Still to solve: pipe bends, service access, case ventilation, and a drip shield between valves and power box.

## 6. Is the piston itself worth it?

Same rule as for the camera. It costs about €30–40 more than a vibration pump with a flow meter (E, C1.0). For it: exact flow without a meter, pressure that follows the coffee, quiet, and one drive for coffee and steam. Against it: **no good evidence that it tastes better.** Gate G4 stays: if a blind test finds no difference, the pump version ships.

## 7. Is it critically better than what is on sale?

**Not on hardware, and not proven yet.** Checked on 25 December 2026.

|Machine|Already does|Leaves open|
|---|---|---|
|[Decent](https://decentespresso.com/compare)|Controls flow, pressure and temperature. Stops by weight with a Bluetooth scale. Its Bengle model has the scale built in|A tool for people who can read graphs. Espresso ready in 89 to 135 s depending on model, steam in 178 to 270 s|
|[Meticulous](https://meticuloushome.com/products/meticulous-espresso-us-in-white)|**Motor piston, pressure, flow, built-in scale for dose and cup.** About $1,850 to $2,245 (from search results, page not readable here)|No steam wand. **Our closest rival**|
|[La Marzocco Linea Mini R](https://clivecoffee.com/blogs/learn/la-marzocco-linea-mini-overview)|Build, steam. Stops by weight with a scale bought separately. About $6,300 to $6,600 in US shops (from search results)|One reviewer notes the paddle is on/off, not flow control|
|[Breville Oracle Dual Boiler](https://www.breville.com/en-us/product/bes995)|Watches each shot and moves its own grinder. $2,999.95|Tied to its built-in grinder|

### How Meticulous works, and what we do differently

No boiler, no pump, no tank. You pour the water for each shot into an open, heated steel chamber ([quick start guide](https://meticuloushome.com/pages/quick-start-guide), from search results). The motor then drives the piston down through that chamber, so the water goes **straight onto the coffee**. It is about 430 mm tall ([Roast Aroma](https://roastaroma.com/gear/meticulous-espresso), read directly).

It is the simplest water path possible: no pipes, no valves to the group, no standing water, nothing to prime. **For one black espresso at a time I see no reason why ours would taste better.**

||Meticulous|C5.0|
|---|---|---|
|Piston|Above the coffee, in the hot chamber|Behind, cold (A: the seal lasts longer)|
|Water|Poured by hand for each shot|Tank of 1.7 l, piston refills itself in 6 s|
|Heating|Each shot, in the chamber. Listed as about 1 min; some [owners](https://www.home-barista.com/advice/are-you-happy-with-your-meticulous-espresso-machine-t104729-40.html) preheat 10 min (from search results)|Next shot's water reheated in about 20 s at 1 kW (C)|
|Milk|No steam wand. Separate unit announced|Steam from the same piston|
|Height|About 430 mm|335 mm|
|Parts that can fail|**Fewer**|More: tank, three valves, can, pipes|

So the tank, the can and the pipes are only justified by milk drinks and several cups in a row. If those did not matter, the Meticulous layout would be the better design and we should copy it.

A motor piston with a scale is therefore **not new and not enough**. Finer water control cannot make a machine critically better either: 2 °C off costs 0.2 points of extraction and 0.3 g/s off costs 0.2, while 5 g too much in the cup costs 0.5 (C1.0, from Schmieder's data). Decent and Meticulous already control all three.

**Where we can win: the person.** Decent shows what happened. Ours has to say what to do next, in one sentence, and rescue the current cup meanwhile.

New bag of coffee, the user's own grinder (S):

|Machine|First good shot, typical|9 in 10 users have one by|Good shots of first 5|
|---|---:|---:|---:|
|Fixed pressure, user changes one click by shot time|4th|10th|2.0|
|**Holds the flow, phone names the clicks**|**2nd**|**4th**|**3.5**|
|Same, if holding the flow does not make the cup more forgiving|2nd|5th|2.8|

The first row is a classic machine, **not** Decent or Meticulous. Against those two only a real test counts.

|Claim|Against|Status|
|---|---|---|
|Tells a beginner the one thing to change|Decent, La Marzocco, probably Meticulous|Simulated|
|Milk drinks from the same single piston|Meticulous|Calculated|
|€900–1,250 (C1.0)|All four|Estimate, no quotes|
|Modules out with one screwdriver|All|Design goal|
|Better taste in expert hands|Decent, La Marzocco|**Not claimed**|

**G10, the test that decides the project.** Ten beginners, three unknown coffees, the same grinder, our rig against a Meticulous and a Decent. Pass: at least one more good shot in the first five, judged by blind tasting and measured extraction. Otherwise there is no reason to build this machine.

Patents to clear before any tooling: Sanremo US 12,042,087 (flow adaptation during the shot, see C2.0) and whatever Meticulous holds on motor pistons, not searched yet.

## 8. Tests, in order

|Gate|Pass|Otherwise|
|---|---|---|
|G1 Piston bench, cold water|Fills itself from a nearly empty tank 200 times, air out in two strokes, holds flow within 5 % against a needle valve|Small priming pump|
|G9 Channel response|Hole made on purpose: pressure falls within 1 s and holds the flow|Reconsider sensing|
|G4 Piston against pump|As C1.0|Pump ships|
|G8 Camera|As 2.4|Stays out|
|**G10 Against the market**|As section 7|**Stop the project**|
