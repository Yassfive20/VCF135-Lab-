> **Superseded by [P2 internal controller](P2/README.md).** Use P2 for procurement. P1 is retained for comparison only.

# VCF125 Lab · Prototype architecture freeze P1 · 24 December 2026

**Decision D18. One professionally integrated, pressure-capable module build. No bespoke PCB order.** This supersedes the earlier platform comparisons for prototype procurement. Frozen at functional architecture level only. No installation or manufacture release. Changes to the functional scope require recording the evidence, change, price impact and validation affected.

## What the premium buys

[EspressoVibeFlow](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/README.md) already provides editable timed pump-power profiles and a local dashboard. Its optional scale supports flow and weight triggers and pressure estimation. P1 retains the pump-only approach and adds calibrated pressure feedback without a scale. Compare the same requested pressure trajectory across different hydraulic restrictions. Do not promise constant puck pressure, flow by mass, active depressurization, independent heater control or continuation after the factory stop.

## Frozen architecture

|Assembly|Function and boundary|
|---|---|
|One external user control box|Header-equipped Seeed XIAO ESP32-C3, USB-powered, local Wi-Fi, recipe memory, logging and protected sensor conditioning. No mains outside the appliance. One keyed low-voltage service link in addition to USB.|
|One protected internal switching assembly|Commercial single-channel timing and gate module, RobotDyn class as evaluation baseline, in the existing authorized pump drive only. Qualified isolation and inhibition required. Original EP5 230 V retained. No separate pump energy source. If no suitable protected location or approved cable path, stop and reopen packaging.|
|Run authorization|Factory start and stop remain authoritative. Preserve factory pre-infusion. Hardware must expire stale permits. Classify using validated timing data, require independent observation if ambiguous. Exclude automatic resume after a complete pause. No probe strokes. Retain normal steam, cleaning and hot water without recipe intervention.|
|Hydraulics|One calibrated pressure transducer in the brew path at an identified point downstream of the bypass branch where verified feasible. Report pressure at that point. Calibrate to an independent reference. Preserve independent relief. Keep original OPV if satisfactory, adjust only if approved, quote a replacement separately. Retain original flowmeter untouched.|
|Software|Timed duty available without sensor. Pressure recipes require a healthy sensor and validated handover. Recipe locked at start. Fixed local execution with or without browser. No remote start. Log target, measured pressure, requested density, saturation and stop reason. Invalid feedback during pressure control latches a fault. No silent fallback.|
|Algorithm|Full-cycle density modulation with fractional carry. Outer pressure regulator with bounded correction and anti-windup. Cannot actively dump pressure or request more than the factory supplies. At 50 Hz, ten cycle opportunities in 200 ms, so verify ripple and settling against the reference before considering phase control.|

## Contract acceptance

1. Technician records stock behavior and resolves any group leak. Confirm exact switch compatibility with factory waveform and half-wave load, protected installation space, sensor materials, pressure margin, isolation, connector retention and thermal limits. Existing [logic mapping](comparison/pump-first.md) is provisional, not an appliance drawing.
2. First prove factory pass-through and timed profiles. Then compare a fixed timed profile with feedback control on three repeatable restrictions, cold and warm, at least three repeats per condition. Use an agreed feasible pressure trace with rising, steady and declining segments. Report measured mean absolute plateau error, peak and ripple, group temperature, accepted strokes, termination and faults. Do not retune between restrictions.
3. Proposed release criteria for pressure mode: plateau mean absolute error at most 0.5 bar per test condition against an independent instrument at the same hydraulic point, no unsafe overshoot, stabilized temperature within 1.5 °C of agreed target, no missed factory stop, no unexpected pumping, restart or steam interference. Complete [independent review and fault testing](docs/validation.md). If feedback fails to improve tracking over timed control, do not claim a performance advantage.
4. Deliver one closed, flashed assembly and labelled user guide, documented rollback parts and technician test record. No customer soldering, crimping, programming or plumbing. Existing demo firmware is simulation only. Firmware implementation is work remaining.

## Quotation request · one unit delivered in France

Quote the following lines separately in EUR including VAT. Identify supplier references, availability, delivery, exclusions and charges for a failed feasibility check. No work or purchases authorized.

|Line|Required scope|Amount|
|---|---|---|
|A|Stock characterization, professional feasibility and electrical review|Open|
|B|Bambino-style timed controller, power module, isolation, USB, housing, harness, flashed firmware and integration with VCF125|Open|
|C|Increment for pressure sensor, approved tap, conditioning, installation, calibration and closed-loop firmware|Open|
|D|Final electrical, leak, thermal and comparative extraction tests, commissioning and delivery|Open|
|E|Optional OPV work only when justified, quote incremental parts and labor after shared access|Open|

Compare A+B+D with A+B+C+D and add E only if required. Ask for each total including any one-time development fees. Treat €200 as a review threshold for total spend, not an approved budget or order. The earlier component model excluded labor and is not a supplier quote.

## Fabrication disposition

JLCPCB has no board to manufacture for P1. The [historical study](comparison/jlc.kicad_sch) uses functional placeholders and the [routed fixture](electronics/bench.kicad_pcb) is a passive adapter. Neither represents the full controller. Do not upload them to obtain a misleading price. Reopen custom PCBA only for a documented shortcoming with a specific remedy or credible all-in savings. [JLCPCB quotation inputs](https://jlcpcb.com/blog/design-process-surface-mount-pcb) require actual production geometry, BOM and placement data.
