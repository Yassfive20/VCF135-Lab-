# Espresso machine C7.0: normal baskets, paper underneath, and pumps instead of the piston

25 December 2026. Proposal, nothing built. Changes [C6.0](../C6.0/README.md). The 3D model still shows the piston and the ribbed basket until the drive is decided.
Tags: **M** stated or measured by others, **C** calculated, **S** simulated, **A** assumption, **E** my estimate, no quotes.

## 1 · Have we made a breakthrough?

**Not in coffee physics.** An expert with a top machine can already make this cup. **Possibly in price:** the control and care of an expert, in a machine at the price of a basic one. That is worth building if two things hold: the cup test below, and the cost estimate.

Ordinary use: a scooped dose with 1 g spread, no weighing by the user (`python3 model/proof.py --check`, S). Rows are kinds of machine, not brands.

|Machine|Same cup again|Extraction|Unevenness, points|
|---|---|---|---|
|About €500 today: fixed 9 bar, stopped by eye|**22 %**|22.1 %|4.0|
|The same, with a kitchen scale and care|43 %|22.1 %|4.0|
|Top machine, fixed recipe, stops by weight|48 %|23.1 %|4.3|
|Top machine, expert who weighs, adapts and uses paper|79 %|24.5 %|1.9|
|**Ours, ordinary user**|**79 %**|24.5 %|1.9|

**Trying to break it:**

|If this is wrong|Same cup again|Extraction|
|---|---|---|
|Paper does nothing|78 %|23.3 %|
|Grind rule is only half right|74 %|24.4 %|
|Grind rule is useless|66 %|24.3 %|
|Grind rule works backwards|55 %|24.3 %|
|Paper and grind rule both fail|65 %|23.1 %|

Across 27 combinations of grind, preparation and dosing habits, ours leads the €500 kind by 50 to 63 points and a top machine with a fixed recipe by 7 to 45. Most of the lead over the €500 kind comes from plain things: weighing, holding the flow, stopping by weight.

**Limits.** The habits are assumed, not observed. Some machines near €500 already soak or stop by volume and would do better than the first row. More extraction is not proven to taste better. Our price is an estimate.

## 2 · Foolproofing

Uses only the scale, pressure, pump strokes and temperature already in the design.

|Mistake|What the machine does|Result|
|---|---|---|
|Too much or too little coffee|Weighs the handle, changes the target weight|**Corrected**|
|Grind a bit off|Adapts time and flow, names the clicks for next time|**Corrected**|
|Grind far off|Too fine: holds 9 bar, stops if the flow stays too low. Too coarse: slows as far as it can. Says how many clicks to change|**Told**|
|Forgot to tamp, or a big channel|Pressure rises late or falls suddenly: lower flow, shot marked|**Partly corrected, told**|
|Wrong basket chosen on the phone|Water needed to fill does not match|**Told**|
|No cup, or a cup in the wrong place|Scale sees no cup: does not start|**Prevented**|
|Cup taken away early|Weight drops: stops|**Prevented**|
|Handle missing or not locked|No pressure after 10 ml: stops|**Limited to a small spill**|
|Handle opened under pressure|Pressure falls: pump off, valve to the tray opens. A mechanical stop on the handle is still needed|**Not solved**|
|Tank empty|Low water sensor blocks the start. Heaters off without water|**Prevented**|
|Started cold|Waits, light shows it|**Prevented**|
|Milk left in the wand|Short steam burst when the lever closes|**Reduced**, wiping stays necessary|
|Hard water, no descaling|Counts litres, heating slows: tells|**Told**|
|Forgot the paper|Cannot be seen reliably|**Not caught**. The cup is as today|
|Stale beans|Resistance and gas are low, but not specific|**Not caught**|

**Must be solved before a prototype:** opening the handle under pressure. It can burn. Needs a mechanical lock that pressure itself holds shut (gate G19).

## 3 · Decisions

|ID|Decision|Status|
|---|---|---|
|C58|**Any normal 58 mm basket works.** No proprietary basket. Replaces the ribbed basket of C50|New|
|C59|**Paper disc under the coffee is the default.** Reusable steel mesh disc as an option, if it tests equal|New|
|C60|Shower screen floats on a light spring, 3 mm travel, to follow different baskets and doses|New|
|C61|**Two vibration pumps replace the piston**, one for coffee, one for steam and filling|**Recommended, to be decided**|

## 4 · Baskets

**My mistake.** In my own C6.0 model, paper in a normal basket and the special ribbed basket gave the same cup: 23.7 % for 18 g. The special basket added cost, cleaning and 12 mm of height for nothing. C1.0 had already said to stay with 58 mm.

**Do different sizes fit one machine?** What matters is where the coffee ends below the rim. For the [VST range](https://cdn.shopify.com/s/files/1/2275/9941/files/VST_Precision_Filter_03-18.pdf) (heights M, coffee depth C at 0.50 g/ml):

|Basket|Height|Free space above its own dose|
|---|---|---|
|15 g|22.0 mm|10.6 mm|
|18 g|24.2 mm|10.6 mm|
|20 g|26.0 mm|10.9 mm|
|22 g|28.0 mm|11.3 mm|
|25 g|30.0 mm|11.1 mm|
|12 g in the 15 g basket|22.0 mm|12.9 mm|

All within 0.8 mm at their own dose, and 2.3 mm for the odd case. A floating screen with 3 mm travel covers them. The handle is open underneath, so basket height does not matter there.

- The user picks the basket once on the phone. The scale weighs the dose. Water, target weight and expected resistance follow from both.
- Cone-shaped 7 g single baskets work, but the evenness claim does not hold for them.
- Pressurised (double-wall) baskets work, but the machine cannot read the grind: a small hole sets the resistance, not the coffee.

**How good is the evidence for paper?** One careful test went from 21 to 24 % ([Ribes](https://decentespresso.com/docs/radial_uniformity_of_espresso_extractions), M). A search summary of [another analysis](https://rmckeon.medium.com/puck-mesh-screens-for-espresso-ca5c69a108ba) says results with paper below were "all over the place"; I could not open it. I found no test of steel mesh under the coffee. Paper costs about €20–55 a year at 3 shots a day (E). **It works in any machine, so it is not an advantage over rivals.**

## 5 · Pump or piston

20,000 simulated shots each, same coffee, basket, paper and recipe (`python3 model/drive.py --check`).

|Drive|Flow error|Same cup again|Extraction|
|---|---|---|---|
|Piston|0.3 % (A)|79 %|24.5 %|
|**Pump, strokes counted**|3 % ([Decent states 2–3 %](https://decentespresso.com/docs/why_was_the_flow_meter_removed), M)|**79 %**|24.5 %|
|Pump with a simple flow meter|15 % (same source)|69 %|24.5 %|

Why: grind and preparation vary far more than 3 %, so extra precision in the drive is lost in them. Below about 3 % it no longer pays.

||Piston|Two pumps|
|---|---|---|
|Cup|Same (S)|Same (S)|
|Noise|**Quieter** (A)|Louder, 60–70 dB according to a weak source|
|Pressure|Smooth|Small pulses, damped. Effect on taste not known to me|
|Drive parts|€75–100 (E)|**€36–54** (E)|
|Weight||**About 2.3 kg less** (E)|
|Air|Must be found and flushed|**Pumps it through**|
|Refill between drinks|6–10 s|**None**|
|Coffee and steam together|No|**Possible**, if the power supply allows|
|Hard-to-make parts|Valve block with sloped bores|**None**|
|Repair|Special parts|**Standard pump.** About 5–6 years is often quoted|
|Price at 20,000 a year, with VAT|€480–620 (E)|**€430–560** (E)|

**Recommendation: pumps.** The piston was my choice. It fails the rule used for the camera, the sensor and the tap: no better cup, more cost. Its one clear advantage is quiet. Keep one piston on the test rig as a reference.

What stays: soak, flow and pressure control, falling pressure on a channel, grind reading, the 95 ml can (cold in, hot out), the trim heater, steam block, scale, rear tank. Air logic of C6.0 shrinks to: heaters stay off until water arrives.

## 6 · Can I confirm it is better?

|Point|Against a normal pump machine|Against Decent or Meticulous|
|---|---|---|
|Pressure and flow control|Better|**Equal**|
|Temperature control|Better|**Equal at best.** Decent claims 0.3 °C; ours is untested|
|Shot customising|Better|**Equal at best.** Theirs is mature|
|Repeatability|Better (S)|Better only against a fixed recipe (S)|
|Predictable for a non-expert|Better, to be shown|**Our best chance**|
|Robustness|Unknown|**Unknown.** They have years of machines in kitchens|
|Price|Similar or higher|**Clearly lower** (E)|

So: **no, not on every point.** Same control as the best, easier, for much less money. That is the claim to prove.

## 7 · If the parts are simple, what is hard?

The parts are not hard. An [open-source project](https://hackaday.com/2022/11/20/homebrew-espresso-maker-modding-with-gagguino/) already gives a basic home machine pressure and flow control with a sensor and a controller (from search results). What costs money and time:

1. Software that is right for any coffee, not only for one.
2. No leaks and little scale after 30,000 shots.
3. Electrical, pressure and food-contact approval.
4. Tooling, stock, returns and service.

This supports your view that high prices are not explained by the parts. It also means others can copy the hardware, so speed, price and software matter most.

## 8 · Tests

|Gate|Test|Pass|If it fails|
|---|---|---|---|
|**G11 Rim**|One machine, one normal basket: nothing, paper, steel mesh; 10 shots each, order mixed|Cup +1 point; mesh within 0.5 of paper|No disc. Paper only if mesh misses|
|**G12 Taste**|The same, blind, matched for strength|15 of 30 find the odd cup, and most of those prefer the disc|No disc|
|**G16 Drive**|Same group and coffee, pump against piston, 30 shots each, blind|No reliable difference in taste, strength spread within 10 %|Reopen the piston|
|G17 Baskets|15, 18, 20, 22 g and 12 g in 15 g|Screen touches the coffee every time, grind reading correct after choosing the basket|More travel|
|G18 Noise|Pump on rubber mounts, 1 m|Under 60 dB|Slower, softer pump or gear pump|
|**G19 Handle**|Try to open at 1, 3 and 9 bar, 100 times each|Cannot be opened above 0.3 bar|No prototype with hot water|

## 9 · The decisive test, one day, no new machine

Needs: any decent 58 mm machine and grinder, a scale, a refractometer, paper discs of 58 mm, 400 g of one coffee.

1. Dial in with **paper** until 18 g gives 36 g in 25–30 s. Do the same **without** paper. Note both grind settings.
2. Write 20 cards, 10 "paper" and 10 "none", and shuffle. Pull the shots in that order. Rinse the group each time.
3. For each: dose, cup weight, time. Stir, cool to room temperature, filter, measure strength twice. Extraction = strength × cup weight ÷ dose.
4. **Pass: paper gives at least 1 point more on average.** If the real gain is 1.5 points and shots normally spread by 1 point, about 87 of 100 such tests pass. If paper does nothing, about 1 in 80 passes by luck (C).
5. On another day, taste: three cups, two the same, one different, blind, 30 rounds, with water added so both have the same strength. **Pass: 15 of 30 find the odd one, and most of those prefer paper.**

If step 4 fails, paper goes and the claim shrinks to repeatability and price. If step 5 fails, the extra extraction is not worth having.
