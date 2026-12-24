# Verification record · r0.6 · 2026-12-24

|Check|Result|Scope|
|---|---|---|
|KiCad 10.0.8 ERC, DRC and schematic parity|PASS|See electronics reports. Default checks and standard libraries, signal fixture only. No product voltage, insulation or safety qualification.|
|Bench divider|CALCULATED|12k series and 10k shunt, 100 nF. Gain 0.4545, 0.5–4.5 V maps to 227–2045 mV nominal. At independent 1% resistor extremes about 225–2068 mV across endpoints. Rth 5.45k, time constant 0.545 ms, cutoff 292 Hz. At 5 V total dissipation 1.14 mW. 10k request pull-down at 3.3 V dissipates 1.09 mW. Check ADC acquisition, grounding and actual calibration. No overvoltage clamp.|
|OpenSCAD tray|PASS geometry only|Rendered simple solid with 40 vertices. No printed fit check.|
|C++ and Node tests|PASS|G++17 with undefined-behavior checks, 101 integer duties, zero, edits, missing timing, wrap, mode, stop, start lockout, recipe and ADC bounds. UI mock checks generated fields, zero preview and encoded POST.|
|Real browser and ESP32|OPEN|Local Chromium launcher lacks its binary. Playwright test included but could not run. ESP32 compiler and board unavailable. No claim of timing, radio or ADC verification.|
|Mains and thermal|HOLD|No electrical load tests, fault trials, temperature readings or independent signoff.|
|Production DFM and installation|HOLD|No approved switch, interface, assembly footprints or fit. No manufacturing package.|

## Acceptance plan and independent review request

1. Close M1–M7 and fit.csv on a representative donor. Attach captures with instrument uncertainty and stock control results. Stop on model mismatch.
2. Qualified electrical reviewer to select applicable appliance, EMC and insulation requirements for the market. Document overvoltage, pollution, altitude, material group, spacings, creepage, protective earth, supply isolation, surge, protective device coordination, fault containment, touch current, moisture, enclosure and cable retention. Require schematic, PCB and assembled-unit evidence. Record reviewer name, credentials, revision, findings and dated signature. **Reviewer unassigned. No approval.**
3. On an isolated professional fixture evaluate open/short switch, controller brownout or reboot, heartbeat loss, wrong mode, broken cable, zero command, idle leakage, missing edges, welded conduction and sensor faults. No unrequested strokes. Verify factory stop, no restart on restoration, current feedback and handling of factory timeout. Characterize interference and missed cycles. Repeat on an approved representative load before appliance trials.
4. Calculate switch dissipation from period-average v(t)i(t) over representative waveforms. Bound junction temperature with measured local ambient and documented thermal path. Log internal compartment, terminals, case, USB regulator and pump temperatures over repeated brew and steam cycles. Require signed margins to actual derated limits. Do not derive RMS current from 48 W divided by nominal mains.
5. Establish the initial machine temperature and pressure baseline. Repeat at least three restrictions, multiple densities and cold/warm conditions with a professional test fixture. Record reference pressure location, bypass return, flow, shot time, group temperature and automatic stop. Proposed goals 9–10 bar dynamic regulation under specified loads, independently safe no-flow limit, stabilized temperature within ±1.5 °C of agreed target. No leaks, no loss of steam, relief or factory stop. Validate low-density and zero pauses for overheating. No estimate displayed without separate calibration and error study.
6. Only after approved design freeze run product ERC, DRC, parity, footprint and manufacturing reviews. Quote-only exports must carry revision and release status. Prototype and repeat safety checks before user release. Capture every failure and retest against the corrected revision.
