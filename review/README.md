# VCF125 Lab | P4 engineering review | 25 December 2026

Decision proposal D23–D29. Supersedes no hardware release. Parent 6291ef8. One machine, owner reports 230 V ULKA EP5. Confirm label, frequency and regional variant. Resolve the reported basket seal issue before qualification.

## D23 | Define success

Reproduce the shape of pump requests through an authorized brew, with a controllable declining finish that survives ordinary variation in how quickly the machine reaches its programmed endpoint. Preserve the stock dial, temperature control, pre-infusion, steam, hot water, timeout, stop and relief. No cloud, phone dependency during extraction, remote start, scale or additional wet components. A timer alone cannot tell whether the extraction reached the finish.

At the pump outlet, pump flow splits into puck flow, bypass and changing stored volume. Coffee retains some water. Even a perfect upstream water counter therefore cannot identify pressure or cup yield. Hydraulic resistance varies during extraction. The owner already uses a single-wall basket in a bottomless portafilter. Keep this assembly for every baseline and comparison. Basket dose capacity is unspecified. The supplied dual-wall basket is outside the project.

### D30 | Pressure and observation correction

Do not target 15 bar or infer operating pressure from a pump rating. The puck is the primary variable restriction. A bottomless holder exposes the basket underside for observation without setting a pressure ceiling. See [pressure and flow](https://www.baristahustle.com/lesson/ae-6-06-pressure-flow-and-solubility/) and [OPV behavior](https://www.espresso.co.nz/frequently-asked-questions/what-is-an-espresso-machine-opv-over-pressure-valve/).

Move temporary professional dynamic brew-pressure characterization ahead of active profiling. Record measurement location, instrument accuracy, brew conditions and observed range. Verify the existing relief arrangement before selecting any OPV. No assumed 9 bar or 15 bar limit. A hard ceiling requires verified hydraulic regulation. Reduced cycle density alone cannot certify one.

Use optional phone video of the basket underside synchronized to dial start. Compare first drops, uneven onset, persistent bare areas and side jets alongside taste at matched coffee, grind, dose and preparation. Visual symptoms are diagnostic clues only. Do not assign numerical pressure or extraction quality from stream shape.

## Evidence and transfer limits

- [Breville regional Mini Barista manual](https://breville-nordic.com/wp-content/uploads/2022/02/BR203063_VCF125X_.pdf), features and shot volume programming. VCF125X documents pre-infusion, dual-wall baskets, programmable one/two cup volumetric endpoints. Check the exact unit. Documentation does not establish a usable sensor output, counting method, pulse resolution, bypass topology or connector. BES870 photos cannot resolve any of these.
- [EspressoVibeFlow driver](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/firmware/components/psm_pump/psm_pump.cpp), [machine settings](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/firmware/machines/breville-bambino.yaml), [design](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/docs/DESIGN.md). Keep whole-cycle distribution, captured trace diagnostics, local profiles, history and test mode. Its US machine distinguishes leakage, steam bursts and hot water using measured widths, spacing and restart behavior. A skipped cycle can change the very signal used to infer operation. Periodic probes can pass current even at zero. Reject copied thresholds, probe strokes, imported pressure curves, unmeasured weight triggers and fixed pre-infusion delays. Its curve uses flow divided by drive fraction under assumptions we cannot verify.
- [Esp32esso dimmer](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/firmware/src/hal/ac_phase_dimmer.cpp), [control loop](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/firmware/src/control/temperature_loop.cpp), [calibration](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/hardware/oster-xpert/pump-dimmer-calibration.md). Keep the machine-specific configuration and measured operating limits. Phase delay changes conduction within half cycles. Its measured Oster dead zone and pressure lookup cannot predict EP5 behavior. A staircase on one changing puck confounds command with elapsed extraction. Compare repeated matched fresh doses in randomized order. No heater takeover or temperature PID.
- [Earlier cost model](https://github.com/Yassfive20/VCF135-Lab-/blob/archive-advanced/engineering/docs/cost.csv). €142.66 each was €285.33 for two internal custom units under assumptions. It is neither a quote nor a one-off switching price. Old passive KiCad fixture cannot switch a pump.

## D24 | Use the factory endpoint

First observe factory-drive shots with the existing single-wall setup. If an isolated read-only water count exists, log total at handover H and at stock stop S separately for each dial setting. Estimate S from previous repeatable shots, never from the future stop of the current shot. Invalidate calibration after reprogramming, basket or plumbing changes. Reject missing mode, inconsistent endpoint, S ≤ H, stale pulses and implausible rate. Never load, emulate or replace factory pulses.

For a valid shot calculate progress = clamp((count − H)/(estimated S − H), 0, 1). Track the high-water mark to prevent backward transitions. Store a short post-handover wetting segment, main drive and taper as bounded knots in progress. Interpolate requests, distribute whole eligible cycles with an accumulator. Keep elapsed time and minimum flow requirements as independent limits. Allow a recipe only if the smallest segment spans at least ten counter increments and measured endpoint uncertainty is smaller than half that segment. These are proposed screening rules. Avoid direct fast regulation on sparse pulses. No zero stage, forced catch-up, automatic new shot or hidden probe. Reaching predicted 100% cannot authorize pumping. Stock stop takes precedence at every instant. Tail continuation only within validated limits. Physical fault and handback strategy requires review before any active output.

If count is inaccessible, use elapsed time after verified handover. Place taper before the earliest stock stop observed across held-out trials, with margin for variation. Bound the final stage until stock stop and flag a truncated shot. If the machine cannot tolerate reduced delivery or the operating mode cannot be distinguished reliably, do not enable modulation. Timed operation never requires a water sensor.

## D25 | Separate authorization, timing and water observation

Require independently reliable brew-only evidence, OEM pump permission and cycle synchronization observable during skips. Characterize factory off, power-up, both cup modes, programming, stop, hot water, steam, purge, cleaning, empty tank and rapid restart. A mode indication alone cannot prove pump permission. Water pulses cannot indicate immediate stop. No assignment of D18/D19 or four-wire harness until the information paths and isolation are known.

Use a protected series interposer inside the appliance only if qualified. Retain all pump energy and protections upstream. A shorted switch may restore full stock pump operation. Independent protection, current verification, loss of logic supply, stuck output, leakage, thermal and insulation review are prerequisites. Do not promise automatic fallback. Restore stock with power disconnected by professional service. No external mains loop. No owner wiring.

## D26 | Electronics and cost

USB-powered Joy-IT ESP32 with integrated antenna in a dry external box, local browser for edit and review. Prefer a keyed preassembled low-voltage cable. Omit screw base for simulation. Archived shop snapshot €14.30 board plus €4.30 cable only if needed. No completed install estimate. Request one all-in professional quote including enclosure, protection, isolation, mating harness, testing, shipping, tax and labour. Reassess around €200 total before ordering. Compare incremental cost of reading stock count including isolation. Target under €20 incremental as a proposed budget. A €50 sensor alone fails the value test. Retain stock OPV unless calibrated service measurements justify intervention. No DAC, external ADC, pressure tee, stock ground tap, external antenna, custom PCB order or Bluetooth dependency.

Evaluate commercial switching first only with documented compatibility with the actual series drive, inductive half-wave load and enclosure. Amp rating alone cannot qualify it. Compare phase control only if testing shows excessive ripple or unusable range with cycle skipping. A custom board becomes worthwhile if necessary to resolve a demonstrated fit, protection or signal problem within budget. Neither path is approved.

## D27 | State machine and firmware

Boot locked → verified idle → fresh brew transition → factory pre-infusion → verified handover → active → wait for confirmed idle. Stop requests immediately on lost permission. Latch aborted shots through transient recovery. Require positively observed end and new brew, with fault acknowledgement where needed. Never let web traffic clock cycles. Capture hardware events separately, snapshot immutable recipes, defer flash writes, store recipe version and calibration ID. Display requested fraction, elapsed time, optional normalized progress, reason for finish and faults. Keep requests separate from measured conduction. Save settings across power cycles, never resume a shot.

## D28 | Reproducible counterexample

Run from repository root with a C++17 compiler.

```sh
g++ -std=c++17 -Wall -Wextra review/replay.cpp -o /tmp/replay && /tmp/replay
```

[Source](replay.cpp) and [recorded run](results.txt). The first two assertions reproduce defects in P3.1, so invert those expectations once corrected. One authorization dropout while brew stays true restarts phase one. A 23 ms software interval faults the simulated loop. The UI can request zero and the simulator assumes authorization, brew and handover together. Keep the existing code off machinery.

The experiment compares the exact default engine, a bounded timed tail and idealized count-triggered steps. Reference 690 requests, threshold 69000 arbitrary units, 80/100/140 units per passed request at nominal 50 Hz. The simulated cap of 30 seconds is arbitrary. No machine data. Equal baseline stage shares isolate the clock change. At 80 the timer ends at 80% of target. At 140 the stock endpoint precedes both timed tapers. The ideal counter enters taper at 10.74 seconds and finishes at 15.02. This demonstrates sensitivity to endpoint timing only. Real pulses, lag, temperature, bypass, factory timeout and changing resistance may erase the benefit.

## D29 | Decision experiment before spending

1. Use the owner’s single-wall and bottomless setup. Check seal, firmware behavior and dial modes. Record five factory-drive brews per intended setting at controlled dose and grind, then vary grind within normal use. Record pre-infusion, first drop, stop and sensory notes. No appliance opening by owner.
2. Technician records synchronized isolated observations on a donor or professionally serviced unit. Verify sensor existence and position, endpoint scatter, minimum tolerated delivery, factory timing and whether modulation corrupts recognition. Check temperature change and relief with temporary service instrumentation. No purchase of a permanent pressure sensor.
3. Replay held-out traces including interruptions, packet loss, delayed events and non-brew modes. Reject any unauthorized requests. Compare fraction of shots reaching taper, spread of the measured progress at taper and duration against the timed fallback. Keep the extra channel only if it resolves missed tapers or materially reduces scatter within budget.
4. Require independent qualified electrical review, mechanical fit, fault testing and stock restoration evidence before any installation. Confirm results in matched blind tasting before spending on packaging. No claims of improved taste, pressure control or hardware compatibility from simulation.
