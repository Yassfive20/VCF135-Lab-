# D17 • One-unit design decision • revision 0.9

Select a professionally assembled module prototype with pressure feedback as the product target. Retain the factory pump and controller. Do not order a custom board yet. This decision replaces D09 as a purchasing strategy and retains the interface constraints of D16. No installation or purchase authorization.

## What to commission

One pre-programmed USB XIAO ESP32-C3, one evaluated full-cycle-capable isolated modulator, a secured low-voltage loom, protected mounting, a labelled reversible machine harness and a calibrated pressure channel. Keep one user-visible control box. Prefer keeping hazardous wiring inside the appliance if space and professional review permit. Test the [module mapping](pump-first.md) against the exact module revision. The installer supplies all soldering, crimping, flashing, hydraulic work, strain relief, safety tests and rollback parts. Customer plugs in USB, chooses a recipe locally and operates the original machine controls. No loose boards or exposed connections.

## Eight design challenges

|Question|Decision|Evidence that would change it|
|---|---|---|
|Can Z-C alone replace authorization sensing?|Try passive observation first. Never assume every edge is a brew. Fail the inference if any required states are indistinguishable.|If stop, steam or purge cannot be distinguished reliably, require an independent isolated signal or abandon that operating mode. No probe strokes or automatic resume from an ambiguous pause.|
|Is a transducer worth it?|Include for measured profiles. Start with read-only telemetry, then qualify closed-loop control. Preserve sensorless timed recipes.|If the pressure port cannot be fitted safely, ship only timed duty after separate validation. A sensor failure during feedback must latch a fault, never silently change recipes.|
|Original meter?|Keep it working with the factory board. Defer tapping it.|Only add an isolated observer after mapping the bypass return, recalibrating against measured delivery and proving no disturbance. No beverage mass claim.|
|Separate SSR?|No redundant modulation stage. One modulator per design.|A safety review may require independent disconnection on a stuck switch. That is a different function.|
|Change the OPV?|Measure before changing. Prefer adjustment over replacement if OEM function and adjustment are verified. Preserve independent relief.|If repeatable flowing pressure already meets the provisional 9–10 bar envelope and relief is sound, keep stock. If a necessary change cannot preserve relief, stop.|
|Pulse skipping or phase control?|Start with full cycles. Compare measured pressure ripple, rise time and repeatability under three restrictions.|Test phase control only if pulse density misses the agreed tracking targets and the power stage is qualified for the waveform.|
|One custom board?|Defer. The same sensor and controller algorithm can run on modules.|Reopen for unresolved timing, packaging, reliability, assembly labor or safety constraints that a specific circuit revision demonstrably addresses.|
|Optimize JLC fees?|Only after interface freeze. Compare Basic/Preferred substitutes using actual cart and identical qualification requirements.|No cheaper substitution without electrical, mechanical, thermal and safety equivalence.|

## Acceptance experiment for the integrator

1. Confirm the machine revision, pump marking, distribution and relief paths, basket seal, thermal protections and pressure location. Use a professionally rated fixture. Establish stock cold/warm pressure, delivered flow, temperature and stop behavior before modification.
2. Compare factory baseline, OPV-only if necessary, full-pass module, timed modulation and feedback modulation on the same fixtures. Re-baseline after any valve change. Use three restrictions, cold and warm starts and at least three repeats per condition. Log measured pressure and reference pressure at the same point, accepted cycles, command, water delivered, elapsed time, stop cause and temperature. Record the sensor site in the UI. No claim of puck pressure from a pump-side measurement.
3. At nominal 50 Hz a 200 ms window gives ten full-cycle opportunities, so one stroke changes that window's average density by 10 percentage points. Carry fractional demand forward. Measure, do not infer, ripple at the hydraulic point. Preserve factory pre-infusion until reliable handover. Never extend factory authorization. Never drive the heater. If the factory requests less than the recipe requires, log saturation rather than forcing the target.
4. Illustrative comparison after validated handover: rise toward 8 bar, hold, decline toward 6 bar. Set timing only after baseline tests. Limit controller output, freeze integral when saturated, treat loss of pressure plausibility as a fault. A persistent low reading must not automatically demand maximum output. Reject pressure mode unless calibration, tracking, stuck-sensor response and independent relief are proven.
5. Proposed acceptance: steady plateau mean absolute tracking error at most 0.5 bar against the independent reference after settling, report peak and ripple separately, no violation of the professionally approved pressure limits, stabilized temperature within 1.5 °C of agreed target and no unrequested pumping, restart, altered stop, steam or thermal faults. Require qualified fault review before enabling real output. If timed control meets the same goals, a feedback algorithm has no demonstrated benefit under those conditions.

## One-off economics

The [0.7 model](cost.csv) estimated €117.20 for modules with pressure and €185.48 for the custom minimum batch with one pressure kit. Those references are not quotes for D17. They exclude labor and OPV work and predate the change of optical driver. A €68.28 saving in module-specific assembly labor would offset that historical custom premium only if custom engineering, rework and other costs were equal. Compare signed all-in offers using the same acceptance tests. Ask for separate prices for electrical integration, hydraulic calibration, valve work, programming and acceptance. No OPV substitution based solely on a catalogue price.

References: [Bambino observed state overlap](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/docs/machines/breville-bambino.md), [Oster phase response](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/hardware/oster-xpert/pump-dimmer-calibration.md), [pressure and measurement location](https://espressoaf.com/info/flow_and_pressure.html). Current demo is simulation-only. This is a decision and test specification, not validated hardware.
