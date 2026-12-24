# Design record 0.6 · 24 December 2026

Basis is START_HERE r0.5. VCF125 is the target despite the repository name. This is a development branch of the design. No appliance connection, installation, purchase or fabrication release.

## System decision

Carry forward C for investigation. Keep one user-visible USB box and one keyed low-voltage cable. A qualified internal subassembly would contain all hazardous circuitry. If there is no protected space or serviceable cable exit, stop and compare a fully certified external assembly. The additional cost of C over B is about €17 per controller at two, €9 at five in the scenario. Neither a safe two-wire series detector nor an internal clearance envelope has been established.

Factory board → existing pump authorization and independent protections → series inhibit function → original pump. There is no parallel feed or auxiliary pump source. USB supplies logic only. Require independent hardware removal of permission on a missing heartbeat, reset, invalid mode or loss of cycle timing. A stuck conducting device can return full factory drive even at commanded zero. Require independent current feedback and a reviewed independent cutoff strategy before claiming fail-off. A fuse alone does not detect normal-current unintended strokes.

Separate functions for the future machine interface

|Channel|Requirement and rejection criterion|
|---|---|
|AUTH|Read upstream request independently of load current. Prove valid with switch open, drive active, drive idle and leakage. If the factory triac cannot latch without the load, reject the proposed sensing scheme. No probe strokes.|
|CYCLE|Provide a phase-qualified full-period event even during suppression. Identify active polarity and startup phase. Timing must arrive before the permitted conduction window. Reject jitter or phase ambiguity.|
|BREW and handover|Distinguish brew from steam, purge, cleaning and hot water by validated independent state. Preserve factory pre-infusion. A timed guess or observing pump current alone is insufficient.|
|REQUEST|One bounded permit for an authorized cycle only. Future hardware must expire permits independently. No static enable, remote start, heater path or autonomous restart.|
|Feedback|Compare measured conduction and requested cycles. Excess or missing strokes latch a fault. Distinguish skipped cycles from machine stop. Keep the factory stop effective at all times.|
|FLOW|Optional high-impedance isolated observer. Establish voltage, source impedance, pulse width, ground domain and loading budget before isolation selection. Compare OEM counts with observer present and absent. No sharing machine ground.|
|Pressure|Optional independently supplied, conditioned transducer. Qualify pressure, proof, wet materials, temperature, supply tolerance, isolation from wetted metal, response, mounting and calibration. No transducer selected.|

No validated factory-only path for other modes yet. A series inhibit can disrupt steam refill or thermal behavior. Validate normal non-brew operation and safe fault shutdown with a qualified reviewer before enabling any load. Require a physical release and distinct new factory shot after a fault. Firmware demo inputs do not implement this hardware.

## Evidence register and donor work order

V means a published statement within the stated scope. I means inference. U means unresolved. Record donor suffix, serial range, market, PCB revision, date, photo IDs, instrument IDs and uncertainty with every measurement.

|ID|Status and evidence|Closure required|
|---|---|---|
|M1|V [Breville VCF125](https://www.breville.co.uk/coffee/espresso/breville-barista-mini-espresso-coffee-machine/VCF125.html) advertises gentle pre-infusion. [Manual p18](https://www.manualslib.com/manual/2130915/Breville-Vcf125.html?page=18) describes programmable volumetric shots.|Capture factory cold/warm single, double, manual stop, steam, purge and hot water sequences including automatic termination, low flow and blocked-flow indications. No inference of meter technology from volumetric control.|
|M2|V [Cafés Solé](https://www.cafessole.com/recambios-breville/1851-valvula-reparto-breville-vcf125.html) lists three distribution valve versions by year. This does not identify an OPV.|Match casting and routing on the donor. Trace relief, return, selector and depressurization separately.|
|M3|I EP5/EX5 48 W remains a family hypothesis from r0.4. U [teardown lead](https://www.youtube.com/watch?v=RMVdG4rsxGI) inaccessible in this review. EM4300 diagram and repair anecdotes remain analogies.|Obtain label, diode and thermal protector identification, drive topology and connector photos on a professionally serviced donor. Confirm supply rating.|
|M4|U Electrical references, leakage, phase, waveform and control response.|Qualified lab to return isolated time-aligned voltage, current, selector state, shot termination and sensor captures for M1, including skipped load. Determine RMS, peak, transient, holding current, commutation, heating and low-flow timeout.|
|M5|U Mechanical and hydraulic interfaces.|Complete mechanical/fit.csv. No customer disassembly.|
|M6|V [Omron SSR precautions](https://www.ia.omron.com/product/cautions/18/safety_precautions.html) describe possible failure to trigger on half-wave loads.|Check topology against manufacturer guidance. Reject unqualified zero-cross parts. Obtain written application suitability and test evidence.|
|M7|V [Seeed XIAO pin map](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/) lists GPIO4 ADC1 and GPIO6 digital.|Verify exact module, USB behavior, ADC calibration and boot states in fixture.|

## Reference code audit

GitHub fetch_commit resolved both r0.4 hashes as commit SHAs. Selected files inspected, no upstream code imported, compiled or licensed into this project.

- [Vibe flow pump L79–97](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/firmware/components/psm_pump/psm_pump.cpp#L79-L97) suppresses second edges and distributes cycles by accumulator but forces probes at zero. Retain the distribution principle only. [Bambino configuration](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/firmware/machines/breville-bambino.yaml#L7) uses 60 Hz. Its flow error behavior and the profile runner's scale timing cannot establish VCF125 behavior.
- [Esp32esso L55–72](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/firmware/src/hal/ac_phase_dimmer.cpp#L55-L72) maps duty to firing delay within a half-cycle. [Oster calibration](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/hardware/oster-xpert/pump-dimmer-calibration.md#L33-L46) shows nonlinear pressure under one puck test. Do not equate phase fraction, stroke density, flow or pressure.

## Decisions appended to r0.4

D09 choose C as investigation baseline, retain B for cost comparison. D10 no deliberate zero probes. D11 isolate the software prototype from the appliance, using Arduino ESP32 and a portable C++ engine for reproducible simulation. D12 defer hydraulic substitutions until M2/M5. D13 keep bench CAD separate from production and withhold exports pending signoff. Revisit D09 after M3–M6.
