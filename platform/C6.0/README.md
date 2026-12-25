# Espresso machine C6.0: better coffee by fixing the puck, at a third of the price

> **Superseded in part by [C7.0](../C7.0/README.md):** normal baskets with paper replace the ribbed basket; pumps are proposed instead of the piston.

25 December 2026. Concept, nothing built. Builds on [C5.1](../C5.1/README.md); layout, piston, tank, heating and steam stay as they are.
Tags: **M** measured by others, **C** calculated, **S** simulated, **A** assumption, **E** my estimate.

**In short.** Good machines already control the water going *in*. The largest flaw I found sits *under* the coffee: in published tests the outer quarter of the puck gave half the extraction of the centre, even with careful preparation. So C6.0 ships with a basket floor that drains right to the wall, and it reads the grind while filling and adapts the shot. Two other ideas of mine, a strength sensor and a shut-off tap under the coffee, did not earn their place and are dropped. **None of this is secret physics: an owner of a Decent could copy it.** What nobody I found offers is all of it as standard, without needing an expert, at a mass-market price.

## 1 · Decisions

|ID|Decision|Status|
|---|---|---|
|C50|**Basket floor drains over the full 57–58 mm**, through a layer that lets water run sideways|New|
|C51|**The machine reads the grind while filling**, then sets time and flow for that puck. Software only|New|
|C52|Strength sensor in the outlet|**Dropped**, stays on the test rig|
|C53|Shut-off tap under the coffee for a pressurised soak|**Dropped**, one cheap bench test first|
|C54|Puck slightly thinner at the wall, by a curved tamper|**Test**, costs a tamper|
|C57|**The machine finds and removes air by itself.** No arming by the user. Cylinder roof becomes a shallow cone|New|
|C55|**One model, one set of parts.** No consumer and prosumer versions; the difference is software|New|
|C56|Price target **under €600** at about 20,000 a year|New target|

## 2 · What an espresso machine has to do

1. Pass the same water through every gram of coffee.
2. Give it the right time for that grind.
3. Hold the right temperature.
4. Stop at the right moment.
5. Do it again tomorrow.

Current good machines do 3 and 4 well. Job 1 is left to the user and the basket. Job 2 is left to the user and the grinder.

## 3 · Job 1: the rim of the puck

[Ribes, 2020](https://decentespresso.com/docs/radial_uniformity_of_espresso_extractions) (read directly): 12 g, one basket type, one coffee, needle tool and precise tamper.

|Extraction, %|Centre|Middle|Rim, a quarter of the coffee|Cup|
|---|---|---|---|---|
|Normal basket, M|25|23|**13**|21|
|Paper under the puck, M|25|24|**22**|24|
|My model, normal, C|25.3||14.7|21.5|
|My model, paper, C|25.0||22.6|24.3|
|My model, full-width drain, C|25.0||22.6|24.3|

**Why.** I first thought the holes explained it: they end at 49 mm in a 58 mm puck. Alone they cost the rim only about 1 point (C). To reach the measured values the model also needs a dense layer at the bottom, coffee that is tighter at the wall, and outer holes choked by fine particles. I chose those three to match two measured cases, so they explain the data but do not prove the cause.

Paper works because water can run sideways through it to the nearest open hole. A fine steel weave bonded on a coarser one does the same job and lasts. It needs a sideways permeability of at least 7.5 × 10⁻¹³ m² at 0.5 mm thickness (C).

**Strength of the floor.** Full pressure on it is about 2.4 kN at 9 bar. My first version, a flat 0.8 mm grid, fails clearly: safety factor 0.04 in the 3D model (pessimistic, since it ignores stretching), and even 5 mm of flat grid gave only about 1.3. **New:** a 1.5 mm grid on ribs 12 mm deep and 10 mm apart gave about 3.4 by hand (C, `python3 model/floor.py --check`), but only 2.7 in the finer 3D check. **Chosen: ribs 15 mm deep in the middle, 11 mm at the wall, plus one cross rib so coffee can run to the centre: safety factor 3.6** at 9 bar (C, one steady load; the tab in the model shows 4.2 from a rougher mesh). Cost: 12 mm less room, now 60 mm from basket to cup rim, and more surface to clean. Not tested: repeated loading, brazed joints, clogging, whether it drips in one place.

**For an 18 g shot:** cup extraction 21.6 → 23.7 % and rim 15.9 → 21.2 % (C). Or the same coffee in the cup from about 16.4 g instead of 18 g.

**Doubts.** One tester, published by a machine maker. [A critique](https://rmckeon.medium.com/a-critique-of-radial-uniformity-experiments-in-espresso-a232f9087ed5) argues that the very edge is fully extracted and that cutting rings hides it (from search results). Baskets with holes to the edge already exist, and Decent [still found](https://decentespresso.com/blog/designing_the_v2_grouphead_parts) that extra flow at the outside helps. Fine weave can clog: the machine should push water through the empty basket once a week and say when it needs cleaning.

**Shape of the puck (C54).** A convex tamper, which leaves the middle thinner, lowered the rim from 13 to 7 % (M). My model gets the direction right but not the size: 13.3 %. The reverse, 3 mm thinner at the wall, gives +0.3 points in the cup (C). Risk: water could slip down the wall. Test it with a printed tamper before believing it.

## 4 · Job 2: reading the grind

While the piston fills the puck, pressure against water volume shows how tight the coffee is. Coarse: more time, slower flow. Fine: less time. All of this happens before the first drop, which is when a shot can still be saved.

Evidence that adapting beats a fixed recipe: in [Ribes' soak tests](https://decentespresso.com/docs/easy_blooming_what_ending_preinfusion_at_a_target_pressure_dynamic_bloom_and_a_pressure_decline_during_extraction_do_to_coffee) (read directly), an adaptive soak followed by falling pressure kept taste scores much steadier across grind settings. With constant flow the score fell from about 4 to 1 out of 5 at the fine end. Extraction hardly changed. His adaptive soak was *shorter* for coarse coffee, mine aims for more total time. **The rule itself must therefore be found on the bench**, not taken from my model.

## 5 · What each idea is worth

4,000 simulated shots each, same coffee, grinder and preparation (`python3 model/shots.py --check`). "Same cup again" means within 1 point of extraction and 0.7 points of strength of that machine's own usual cup.

|Machine|Same cup again|Unevenness inside the puck, points|Extraction|
|---|---|---|---|
|Classic: fixed 9 bar, stop by weight|46 %|4.0|22.1 %|
|Best rival recipe: soak, controlled flow, stop by weight|66 %|4.3|23.1 %|
|**+ full-width floor**|68 %|**1.9**|**24.3 %**|
|**+ reads the grind (C6.0)**|**80 %**|1.9|24.5 %|
|+ strength sensor with 3 % error|81 %|1.9|24.5 %|
|+ tap, if the soak closes a quarter of the unevenness|79 %|1.8|24.7 %|
|+ tap, if it closes half|79 %|1.7|24.8 %|
|+ puck thinner at the wall|80 %|1.4|24.7 %|
|Rival recipe that also reads the grind, normal basket|79 %|4.4|23.3 %|

C6.0 beat the best rival recipe in all 18 combinations of grind, preparation and weak-spot assumptions that I tried.

**Limits.** All spreads are assumed. The simulated machine corrects with the same rule the simulation uses for grind, so 80 % is a best case. Taste is not simulated. No row stands for a named machine.

- **Strength sensor dropped.** Its own error is about as big as the spread it should remove. [New work](https://pubmed.ncbi.nlm.nih.gov/42049718/) (Nature Communications, April 2026; I read the [preprint](https://www.arxiv.org/pdf/2501.14950v2)) shows that electric charge follows strength in filter coffee, but the signal changes by about 50 % with roast and the electrode fouls. Reopen if the error falls below 1 % in espresso.
- **Tap dropped.** Even if it closes half of the unevenness it does not make shots more repeatable, and it adds a dirty, pressurised moving part in the handle. Adjustable outlet valves are also old: [US 6,382,083](https://patents.google.com/patent/US6382083B2/en) is listed as expired.

## 6 · Which shots can be saved

|Problem|Saved?|How|
|---|---|---|
|Grind a bit coarse or fine|**Mostly**|Read during filling, time and flow adapted|
|Dry rim|**Mostly**|Basket floor|
|Slightly wrong dose|Yes|Scale, target cup weight follows|
|A real channel|**Partly**|Pressure drops by itself; see C5.0. The coffee it bypassed stays under-extracted|
|Grind far off, stale beans, bad water|No|The phone says what to change|

## 7 · Air in the cylinder (C57)

Air matters twice: it squeezes like a spring, so pressure arrives late (1 ml: about 0.5 s at brewing flow, C), and it would spoil the grind reading of section 4.

**Where it comes from:** an empty machine, a tank run dry, a one-way valve that leaks overnight, and heating, since cold water gives off about 1.5 ml of air per can when heated (C).

**How it leaves.** The cylinder stands upright with its outlet at the top, so air goes out before water. **New:** the flat roof becomes a shallow cone with a matching piston crown, so no bubble can hide in a corner. Air passes through the top of the hot can to the group and out through the drain valve into the tray, not through the coffee.

**Air pocket fixed.** In the first 3D version the one-way valve chamber sat above its outlet and could hold 0.17 ml, just under what the machine can notice. The chamber is now lower and the bores rise about 3.5° to the outlet; no trapped volume is left in the block (C). **Still a high point:** the pipe from the cylinder drops 67 mm to the hot can. A purge at 8 ml/s runs at about 0.6 m/s there, which should carry bubbles down (A, part of G15).

**New problem.** Sloped bores cannot be drilled straight from outside, so the block needs plugged cross-drillings, two halves or a casting. One wall is only about 1.7 mm and has not been tested at 9 bar. This affects cost.

**How the machine knows.** It closes the outlet and squeezes gently to 3 bar. Water hardly gives; air does.

|Air trapped|Piston moves|Encoder steps|
|---|---|---|
|None|0.02 mm|1–2|
|0.3 ml, the limit|0.15 mm more|11|
|1 ml|0.5 mm more|38|

All C (`python3 model/air.py --check`); seals and pipes also give a little, so the machine learns its own zero after the first good purge.

|When|What happens|
|---|---|
|First use or after running dry|About 3 strokes, 1 minute. **Heaters stay off until the squeeze test passes**, so the can never heats empty|
|Every morning|One squeeze test during warm-up. Purges only if it fails|
|Before every shot|Squeeze test after the refill, about a second. If it fails: one purge into the tray, then test again|
|Tank nearly empty|Sensor blocks the refill before air can be drawn in|
|Three purges fail|Light on, the phone names the likely cause: tank, valve or seal|

The handle can be in or out, because the purge goes to the tray. The air between the shower and the coffee is separate: it leaves through the group's air valve while the space fills. After a shot the coffee valve closes before the group is drained, so no air is drawn back.

## 8 · Better than the others?

- **Against a normal setup of any of them, same coffee and grinder:** I expect more even extraction and more repeatable cups. That is a prediction (C, S), not a result.
- **Against an expert with a Decent or Meticulous, a full-width basket and an adaptive recipe:** about equal. Both can run such recipes.
- **So the lead is that it is standard, automatic and affordable.** That is hard to defend with patents and easy to defend with price and volume.

## 9 · The Model T part: price

You are partly right about markup. De'Longhi's professional division, which owns La Marzocco and Eversys, kept about 27 % of its 2025 sales as adjusted operating profit (EBITDA), against 13 % for its household division in early 2025 (search results, not checked in the filings). That is high. But remove all of it and a $6,300 machine still costs well over $4,000. The rest is heavy parts, small volumes, dealers and hand assembly. **Those are what to design out.**

|Rule|What it means here|
|---|---|
|One model|One frame, one colour at launch, one basket size|
|One motor|The same piston makes coffee and steam. No pump, no flow meter|
|No boilers|95 ml can and a 1 kg aluminium block|
|Bent sheet and standard parts|Standard screw, motor and seals; four modules, one screwdriver|
|Sold direct|No dealer margin; public spare parts and drawings|
|Knowledge in software|The user needs a grinder and good beans, not a course|

|All E, no quotes|1,000 a year|20,000 a year|
|---|---|---|
|Parts and assembly|€305–415 (C1.0)|€215–290|
|Shipping and warranty|€60|€45|
|Share kept for company costs and profit|40 %|35 %|
|**Price with 20 % VAT**|**€730–950**|**€480–620**|

Biggest cost risks: the 15.4 kg weight, certification and tooling, none of which is priced yet.

## 10 · Tests, cheapest first

|Gate|Test|Pass|If it fails|
|---|---|---|---|
|**G11 Rim**|On any good machine: normal basket, paper, full-width woven floor; 10 shots each, rings and whole slices measured|Rim at least 85 % of centre, cup +1.5 points|Drop C50|
|**G12 Taste**|Same shots, blind, matched for strength|Full-width preferred by 20 of 30 tasters|The extra extraction is not worth having|
|**G13 Grind**|Five grind settings, fixed recipe against adaptive recipe, blind|Strength spread halved, no setting rejected|Keep the fixed recipe, give advice only|
|G14 Curved tamper|Printed tamper, 0, 2 and 3 mm|Rim up, no wall channels|Flat tamper|
|G15 Air|Dry machine, then 24 h standing, then tank run dry; 50 times each|Finds 0.3 ml every time, first fill under 90 s, never heats an empty can|Small air valve at the top of the cylinder|
|G10 Rivals|From C5.0: against Decent and Meticulous, same coffee|Better or equal cup, more repeatable|Do not build|

G11 and G12 need no new machine: one existing machine, a basket sample and a refractometer. They decide whether the main claim is true.
