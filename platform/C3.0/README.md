# Espresso machine C3.0: driven plate and a complete feedback loop

> **Superseded in part by [C4.0](../C4.0/README.md):** the motor plate is dropped and the camera moves below the basket. Section 4 understates the camera, because it assumed every channel starts suddenly.

25 December 2026. Concept, nothing built. Builds on [C1.0](../C1.0/README.md) and [C2.0](../C2.0/README.md); where they differ, this file wins. Calculations: `python3 model/feedback.py --check`, output in `model/results.json`.
Tags: **C** calculated here, **A** assumption, **E** my estimate, **S** simulated from assumptions: ranks designs, does not predict cups.

## 1. Changes

|Item|C2.0|C3.0|
|---|---|---|
|Stir and press|Challenger|**Dropped.** Puck, basket and cup stay|
|Needle on the machine|Yes|**Removed.** All advice goes to the phone. One light remains: ready, or look at the phone|
|Plate|Slides by itself|**New: driven by a motor**, with four positions|
|Cup weight|Estimated from the piston, ±1.2 g|**New: scale in the tray, standard on every machine**|
|Dose|Guessed from fill water|**New: weighed before brewing**|
|Roast and look of the coffee|Phone photos|**New: camera and lights in the head**, looking down at the tray|
|Taste|One tap, loosely defined|**New: defined question and defined response**|

**Correction to C2.0.** The self-squeezing plate was listed as possibly new. It is not: [CN120529852A](https://patents.google.com/patent/CN120529852A/en) (Opus Solar, priority January 2023, pending) claims a plate pushed onto the coffee by water pressure through a constriction. Ours is now moved by a screw and does not rely on a constriction, but an attorney must compare them.

## 2. The plate: how it moves, and how it stays still

A small 24 V stepper motor in the head turns a 2 mm pitch screw. The screw moves a 10 mm rod through one seal, and the rod carries the plate. Water sits above and below the plate, so pressure almost cancels: at 9 bar only 71 N pushes on the rod (C).

|Position|What happens|
|---|---|
|**Up**|Parked clear of the basket so the handle can go in and out|
|**Press**|Comes down at 5 mm/s, stops at contact, then levels and tamps at 200 N. During a shot it can add up to 400 N (1.5 bar)|
|**Hold**|Motor off. The screw cannot be pushed back, so the plate stays exactly there, even without power|
|**Off**|Parks 2 mm above the coffee. The machine then behaves like a normal one|

- Torque 0.18 N·m to tamp, 0.43 N·m for a full squeeze at 9 bar (C, 35 % screw efficiency A). An ordinary small stepper.
- One motor step is 10 µm, so contact position gives puck height. Expect about 14 mm for 18 g and 0.8 mm per gram (C, density A). It cross-checks the scale.
- Default in a shot: press, hold during wetting so the coffee cannot swell unevenly, then stay. If resistance falls suddenly, one small extra squeeze. If that fails, reduce flow and mark the shot. It never chases.
- After the shot: vent pressure, lift, then release the handle.
- Moves only with the handle locked. Force is limited by motor current. On power loss it stays put and pressure vents. A hex key on top lifts it by hand.
- The handle lugs must carry 2.8 kN: full pressure plus full squeeze (C).
- Weak point: one hot moving seal. It must come out from above without opening the machine.

|How to move it|Verdict|
|---|---|
|Water pressure alone|Cannot hold, cannot be switched off, pending patent application|
|Water pressure from the piston, with a valve|One motor fewer, but position unknown and cannot adjust during a shot|
|Hand lever with a spring|Cheapest, pleasant, no adjustment during a shot. **Fallback**|
|Motor and screw|Does all four positions, measures height, tamps. **Selected for the rig**, about €25–35 (E)|

The motor can imitate every other option in software, so one rig decides between them.

## 3. What the machine knows, and how

|Question|Measured by|Expected error|When|
|---|---|---|---|
|How much coffee?|Tray scale, filled handle minus its stored empty weight|±0.35 g (A)|Before brewing|
|Light, medium or dark?|Camera with white and near-infrared light, checked against a white patch on the tray|Three to five classes; error to be measured|Before brewing|
|Clumps, holes, uneven bed?|Same picture|To be measured|Before brewing|
|Packed as expected?|Plate height and force|0.1 mm target (A)|After locking|
|Is the grind right?|Resistance: pressure ÷ flow, **corrected for the weighed dose**|±3 % (A)|From about second 10|
|Did water break through?|Sudden fall in resistance, jump on the scale|S, section 4|During|
|How much came out, how fast?|Tray scale, live|±0.35 g at stop (C/A)|During|
|Colour, crema, both streams even?|Camera|Description, not a quality score|During and after|
|How strong?|Optional: the user's refractometer reading entered in the app|Extraction ±0.5 points with weighed dose and cup; ±1.8 if the dose is guessed (C)|After|
|**Was it good?**|**The person**|Honest answer, noisy|After|

- The camera sits beside the group, 62 mm off-centre, 17° off vertical. Its line of sight clears the locked handle by 5 mm (C). The window is flat, warm and wiped with a finger.
- Near-infrared roast sensing is established: a [Philips patent](https://patents.google.com/patent/US9804081B2/en), listed as expired for unpaid fees in the US, covers reading roast and fineness of ground coffee this way.
- Grind size cannot be trusted from a picture. The first shot measures it through resistance. After two or three shots the machine also knows what one click does on that grinder, so the first advice is "a little finer" and only later "2 clicks finer".
- Built-in strength sensor: still no. I found no espresso validation for conductivity.

## 4. Does more sensing help? (S)

Simulated single faults, right cause named:

|Sensors|All shots|Low dose found|Poor preparation found|
|---|---:|---:|---:|
|Shot time only|69 %|52 %|37 %|
|C2.0, pressure and piston|90 %|80 %|95 %|
|Plus dose scale|97 %|100 %|95 %|
|Plus camera|98 %|100 %|97 %|

The scale earns its place. **The camera adds little to diagnosis.** It is there for roast, for catching clumps before coffee is wasted, and for showing the user what happened. It must prove that at gate G8.

## 5. The loop: two questions, never mixed

**Question 1: was it made as planned?** The machine answers with measurements. If not, it corrects preparation and does not touch the recipe.
**Question 2: did you like it?** The person answers with one tap. Asked only when question 1 is yes.

|Moment|Machine does|Phone says|
|---|---|---|
|Before: 15 g instead of 18|Light turns amber, waits|Only 15 g. Add 3 g, or make a 30 g cup|
|Before: clumps|Same|Stir the grounds, then try again|
|Before: dark roast, light-roast recipe|Offers the right recipe|This looks dark. Use 90 °C and a shorter cup?|
|During: grind too coarse|Holds flow, so the cup is still drinkable|Grind finer|
|During: grind too fine|Holds 9 bar, accepts a slow shot|Grind coarser|
|During: breakthrough|One small squeeze, then less flow|Water broke through. Stir and level|
|After: well made, sour and strong|Next cup larger|Next cup: 41 g instead of 36|
|After: well made, sour and weak|Hotter and slower|Nothing to change, I will adjust|
|After: well made, bitter and weak|Next cup smaller|Next cup: 31 g|
|After: well made, bitter and strong|Cooler and faster|Nothing to change, I will adjust|

One change per shot. Badly made shots never train the recipe. Every shot stores: bean, roast, dose, height, resistance curve, water, cup weight, temperature, picture, answer.

Starting recipes, barista convention and not measured here: light 94 °C, 1:2.5; medium 93 °C, 1:2; dark 90 °C, 1:1.8. Dose follows the basket rating, not a universal 18 g.

Simulated beginners, share of good shots (grind in range and extraction within 1 point of the person's liking) (S):

|Machine|Shot 1|Shot 3|Shot 5|Shot 10|
|---|---:|---:|---:|---:|
|Ordinary, judged by shot time|23 %|38 %|38 %|38 %|
|Full sensing, taste never asked|27 %|42 %|43 %|43 %|
|C2.0 with taste, no scale|24 %|58 %|71 %|79 %|
|**C3.0: full sensing and taste**|27 %|64 %|78 %|86 %|

**The taste tap matters more than any sensor.** The machine can prove a shot was made correctly. It cannot know you enjoyed it. With taste answers twice as unreliable the order stays the same (shot 10: 81 % for C3.0, 74 % without the scale, 42 % without taste).

Not unique: Breville/Sage machines already [correct the next dose and advise on grind](https://www.breville.com/en-us/onramp/retail/bes881). What we add is weighing input and output, and separating a badly made shot from a wrong recipe.

## 6. Decisions

|No.|Decision|
|---|---|
|C27|Puck, basket, cup. Option C of C2.0 closed|
|C28|No needle. One light, two levers, one dial. Advice only on the phone. Replaces C24|
|C29|Motor-driven plate on the rig, with an Off position. Hand lever as fallback|
|C30|Scale in every machine: dose before, cup after. Replaces the prosumer option in C1.0|
|C31|Camera with near-infrared light in the head. Replaces C26|
|C32|Separate "made as planned" from "liked". Recipe learns only from well-made shots|
|C33|No built-in strength claim. Accept refractometer readings|

Added cost over C2.0: scale €5–7, camera €8–11, plate drive €25–35, so roughly €40–55 in parts (E, no quotes).

## 7. Tests

|Gate|Pass|Otherwise|
|---|---|---|
|G3b Plate|Same pucks with Off, Hold and Adjust, 30 each: spread in extraction a third lower than Off|No motor. Keep Off, or the hand lever if tamping alone is worth it|
|G8 Sensing|Dose ±0.5 g, cup ±0.5 g on a wet, warm tray; roast class right 9 times in 10 on 20 coffees; window readable after 200 shots|Phone photo for roast, no built-in camera|
|G5 Loop, revised|10 beginners, 3 coffees: 7 of 10 shots good by attempt 5, against 10 using shot time only|Simplify advice|

**First build:** the scale, pressure sensor and app questions need no new machine. They can be tried around any existing espresso machine for the cost of a few parts.

## 8. Not covered

CAD, schematics, seal selection, app screens beyond the principle, grinder integration, new total cost.
