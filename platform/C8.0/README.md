# Espresso machine C8.0: press the coffee, not only the water. Two prototypes

25 December 2026. Concept, nothing built. Builds on [C7.0](../C7.0/README.md).
Tags: **M** measured by others, **C** calculated, **S** simulated, **A** assumption, **E** my estimate, no quotes.

> **Withdrawn the same day. Do not build from sections 1 to 6.** The press is dropped from both prototypes.
>
> 1. **It was not new.** C3.0 had a motor-driven plate that tamped, held and squeezed. C4.0 dropped it for lack of evidence (C34). This document brought it back without saying so. The pending application CN120529852A was also already known from C3.0, so the last line of section 7 is wrong.
> 2. **The evidence has not changed.** Tamping pressure had no detectable effect on extraction in a peer-reviewed study (Kuhn 2017, abstract only). No published test of pressing during a shot was found.
> 3. **The model was too kind.** It let the crack tighten together with the coffee around it. An open hole does not. Then the press squeezes the good coffee and **sends more water into the hole** (C):
>
> |Water|Press|Water through the hole|
> |---|---|---|
> |6 bar|none|24 %|
> |3 bar|none|18 %|
> |1.5 bar|none|15 %|
> |6 bar|2 bar|**39 %**|
> |6 bar|3 bar|**49 %**|
>
> At 3 bar of press, two thirds of the hole must close just to break even with no press at 6 bar, and about four fifths to match simply lowering the water to 1.5 bar.
> 4. **"No pump can change how the water divides" is wrong for an open hole.** Less pressure lowers its share, as C5.0 already said. A pump or a piston can do that.
>
> The simulated 99 % for cracked shots is therefore not valid. **What stays:** two prototypes A (pump) and B (piston), normal baskets, paper, the passive screen on a light spring from C7.0, and dropping the water pressure when a crack opens.

## 1 · Decisions

|ID|Decision|Status|
|---|---|---|
|C70|**New: a soft water cushion presses on the coffee before and during the shot.** It is the third control, next to flow and temperature|Candidate breakthrough, to be tested first|
|C71|**New: grind slightly coarser on purpose.** The press then works half on and can tighten or let go|New|
|C72|**New: two prototypes, A pump and B piston**, with the same group, press, scale, heating and software|New, replaces C61|
|C73|**New: no tamping by hand.** The cushion does it|New|
|C74|**New: the handle is locked by the cushion pressure itself**|Proposed answer to the open safety point of C7.0|
|C60|Spring-loaded shower screen|Replaced by C70|

## 2 · Why every machine is stuck, from the physics

1. Water flows through many paths in the coffee side by side. Each path takes `its openness ÷ total openness` of the water.
2. Pump speed and water pressure are not in that fraction. **At a given state of the coffee, no pump and no piston can change how the water divides.** They only change the total.
3. Example (C): a weak spot of 3 % of the surface, ten times more open, takes **24 %** of the water. At any flow.
4. The grains are only pressed together by the drag of the water. That load grows from **zero at the top** to full pressure at the bottom ([Waszkiewicz and others](https://arxiv.org/html/2512.21528), M and C). The top of the coffee is never held.
5. The same paper saw the coffee lift and split when pressure was switched off and on, and flow rise without more coffee dissolving.

So the missing control is a force on the coffee that does not depend on the water.

**What a press does to flow** (law of the same paper, extended by me to an added load, C): `Q = 1.90 K [(1−s/12)⁴ − (1−(s+P)/12)⁴]`, s press and P water, in bar.

|Press|Force on 58 mm|Flow at 6 bar water|
|---|---|---|
|0 bar|0 N|1.78 g/s|
|1 bar|264 N|1.28 g/s|
|2 bar|528 N|0.89 g/s|
|3 bar|793 N|0.59 g/s|

- Coffee ground so coarse that it is three times too open would run at 5.3 g/s. A press of 3.25 bar brings it back to 1.6 g/s (C).
- The coffee responds in about 0.5 to 1.6 s (C, consolidation time, assumed stiffness 3–10 MPa). Fast enough for a 30 s shot.
- An open hole closes if the wet coffee is weaker than about 50 kPa at 3 bar (C, tunnel rule for clay-like material). Coffee also has friction, which helps a hole stay open. **This is the unknown that decides the project.**

**Why soft.** A hard plate gives the same height everywhere, so dense places carry the load and loose places stay loose. A water cushion gives the same pressure everywhere, so loose places are squeezed more.

## 3 · The feedback loop

**Before the first drop: set**

|Sees|Decides|Does|
|---|---|---|
|Coffee weight, from the tray scale|Target weight in the cup|Tamps with the cushion at 1 bar|
|Water pressure against water volume while filling|How open the coffee is|Sets the press so that about 6 bar gives the wanted flow, and sets the time|

**During the shot: hold and repair, about ten times a second**

|Sees|Means|Does|
|---|---|---|
|Pressure drifts down slowly at the same flow|Coffee dissolves and opens|Adds a little press|
|**Pressure falls more than 10 % within a second**|A crack. The 3 % example gives a 36 % drop (C)|**Stops the water, presses at 3 bar or more for about 2 s, continues**|
|Pressure rises|Coffee clogs|Lets the press go, then lowers flow|
|Cup weight|How much is left|Stops at the target weight, minus the after-drip|

Press plus water stays at 10 bar or below, so the handle carries 2.6 kN instead of 2.4 kN.

**After the shot: learn**

|Sees|Does next time|
|---|---|
|Press level that was needed|Starts there. If it was above 4 bar or at zero: tells how to change the grind|
|Cracks in the same basket again and again|Says so: basket or preparation|
|"Too sour" or "too bitter" on the phone|Changes time and temperature one step|

What it cannot do: see where in the coffee the crack is, undo what is already in the cup, or measure taste.

## 4 · What it gains

`python3 model/press.py --check`, 20,000 shots per row (S). All machines weigh, adapt to the grind and use paper.

**A crack opens in the shot, same coarser grind for all:**

|Machine|Same cup as usual|Extraction|Water pressure|
|---|---|---|---|
|Pump or piston, adapts flow|66 %|23.3 %|1.6 bar|
|Ours, press closes nothing|66 %|23.4 %|5.4 bar|
|**Ours, press closes a quarter of the crack**|**99 %**|23.8 %|5.4 bar|
|Ours, press closes half|100 %|24.1 %|5.4 bar|

**A normal month**, varying grind and preparation, a crack in every fifth shot:

|Machine|Same cup as usual|Extraction|
|---|---|---|
|Best adaptive machine, usual grind|81 %|24.5 %|
|The same, ground coarser|94 %|23.9 %|
|Ours, press closes nothing|94 %|23.9 %|
|Ours, press closes half|97 %|24.1 %|

**Read this fairly.**
- Most of the step from 81 to 94 % comes from grinding coarser, and anyone can do that. But without a press the water is then only at about 1.4 bar, where pressure-made texture and crema are doubtful. With the press it is at about 5 bar.
- The press itself earns its place on **bad shots**, on real pressure at any grind, and by removing the tamper.
- It does not raise extraction. On a good day an expert's cup is as good.
- If the press closes nothing, there is no breakthrough in evenness.

## 5 · The two prototypes

||**A: pump**|**B: piston**|
|---|---|---|
|Brew water|Vibration pump, strokes counted|Cold piston, 44 mm bore, 75 mm stroke|
|Cushion|Second vibration pump|One small vibration pump|
|Group, press, basket, scale, heating, steam, tank, software|Same|Same|
|Question it answers|Is a cheap pump good enough with a press?|Do smooth flow and silence give a better cup?|
|Parts for one prototype|€900–1,250 (E)|€1,300–1,900 (E)|
|Price at 20,000 a year, VAT included|€460–605 (E)|€510–665 (E)|

The press adds €15–25 of parts in series (E): silicone cushion, stem, springs, valve, second pressure sensor.

**Geometry.** 3D models of both are being drawn; results follow here.

## 6 · Tests, in this order

|Gate|Test|Pass|If it fails|
|---|---|---|---|
|**G20 Press cell**, before either prototype|Basket, water at 3 bar, weights or a lever on a perforated plunger. Flow at 0, 264 and 528 N|Flow falls by at least 30 % at 528 N. The law says 46 % (C)|Stop C70|
|**G21 Hole**|Same cell, 2 mm hole through the coffee, soft pad and hard plate, 10 each|At least a quarter of the crack closes, measured as in the model|No repair claim. The press is then only for tamping and pressure|
|G22 Group|Cushion with cold water, then hot, 1,000 cycles|No leak, no crack, reaches 15, 18 and 22 g baskets|Hard plate, or spring screen of C7.0|
|G19 Handle|Try to open at 1, 3 and 9 bar|Impossible above 0.3 bar|No hot water|
|G23 A against B|Same coffee, 30 shots each, then blind tasting|A chosen if there is no reliable difference|B, if it wins|
|G24 Against the best rival|Same coffee and grinder, 30 good shots and 30 with a hole made on purpose, blind|Ours preferred on the damaged shots, not worse on the good ones|No product claim|

G20 and G21 cost about €150–250 (E) and need no machine. **Cold water and an eye shield: 3 bar on a loose basket can spray.**

## 7 · Risks

|Risk|Size|Action|
|---|---|---|
|Pressing does not close cracks|Decides everything|G21 first|
|Cushion cools the brew water|About 1.8 °C at 3 mm silicone (C)|Sensor below the cushion, trim heater corrects|
|Silicone tires, taints or tears|Unknown|G22. The part is replaceable|
|Coarser grind tastes thinner|About −0.6 points extraction (S)|G24 decides|
|**Patents**|Varying the press during the shot is described by [Melitta, 2015](https://patents.google.com/patent/US20160366905A1/en) and claimed, with learning, in a [pending application](https://patents.google.com/patent/WO2024148392A1/en) from 2023|Patent attorney before money goes into tooling. I found no machine on sale that does it, after a limited search|

The idea came from the physics above. The search afterwards showed that others had thought of pressing too. What I did not find: the soft cushion, the coarser working point and the crack repair together.
