# 0.8 • Pump-only prototype design review

D16 supersedes the assumption in the [0.7 drawings](./README.md) that AUTH, CYCLE and BREW are available separately from a retail dimmer. They are software requirements or additional sensing functions. Neither design is released for machine installation. 0.7 prices are historical scenarios.

## What comes in the box

|Item|Module route|JLCPCB route|
|---|---|---|
|Electronics received by integrator|One header-equipped XIAO ESP32-C3, one RobotDyn single-channel AC dimmer with separate timing and gate pins|One custom assembled design, likely two copies for the minimum order. No XIAO or retail dimmer needed.|
|Integrator supplies|Retained four-way logic loom, protected mounting, any approved suppression, harness and box|Programming jig, verified housing and harness, protection parts if not populated, programming and acceptance test|
|Appliance work|Qualified technician fits reversible interface after donor tests|Same. JLC does not install or validate the appliance.|
|User receives|One flashed, enclosed kit installed by technician|Same|
|User actions|Connect USB, select recipe on local Wi-Fi, use Breville selector|Same|

### A • Module study

```mermaid
flowchart TD
  USB[USB adapter] --> MCU[XIAO ESP32-C3]
  MCU -->|3V3 and logic return| DIM[RobotDyn one channel]
  DIM -->|Z-C to D5| MCU
  MCU -->|D1 to PWM| DIM
  BR[Factory pump command] --> DIM
  DIM --> EP[Original EP5]
  PT[Optional protected pressure input] -->|D2| MCU
```

[RobotDyn specification](https://robotdyn.com/ac-light-dimmer-module-1-channel-3-3v-5v-logic-ac-50-60hz-220v-110v) and [XIAO pin map](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/). Pin names take precedence over physical order. Do not copy the original DevKit GPIO numbers to the C3.

|Logic harness function|XIAO|RobotDyn|Acceptance before connection|
|---|---|---|---|
|Logic rail|3V3|VCC|Check exact revision supports 3.3 V and available rail current|
|Logic return|GND|GND|Isolated logic side only|
|Timing input|D5 / GPIO7|Z-C|Prove logic levels, polarity and that debug/boot states cannot drive the input|
|Request output|D1 / GPIO3|PWM or DIM|Check gate input current and active polarity. Require inactive at boot, disconnect and reset. Add a buffer if required.|

This is the proposed four-wire low-voltage mapping for an integrator. It does not identify any OEM mains terminals. Require a locking preassembled cable, no loose jumper leads in service. No separate SSR, flow adapter, heater modification, hydraulic change or scale for the first timing test. The internal pump cable intercept needs both factory-side and pump-side connections. Never substitute unswitched mains. The module supplies a switching function, not an independent pressure controller.

### B • Custom single PCBA study

```mermaid
flowchart TD
  US[USB-C sink and ESD] --> REG[3.3 V regulator]
  REG --> U[ESP32-C3-MINI-1-N4]
  F[OEM pump drive] --> Q[Series switching stage]
  F --> Z[Isolated timing detector]
  Z -->|GPIO7| U
  U -->|GPIO3| G[Default-off buffer and timeout]
  G --> O[Random-phase optical driver]
  O --> Q
  Q --> P[EP5]
  P --> S[Isolated current observation]
  S -->|Accepted stroke| U
  A[Optional pressure conditioning] -->|GPIO4| U
```

Proposed JLC population, subject to engineering review

|Group|Populate|Why|
|---|---|---|
|USB and logic|USB-C receptacle, separate CC resistors, data protection, 3.3 V regulator, decoupling, boot and test pads, ESP32-C3-MINI-1-N4|Replaces development board. No AC/DC converter.|
|Timing|Isolated detector and conditioned logic receiver, raw timing test point on safe side|Measure pulse width and spacing. A raw edge does not prove a brew request. Select detector threshold after capturing leakage.|
|Control|Default-off buffer and independent bounded permit, [onsemi MOC3052M](https://www.onsemi.com/pdf/datasheet/moc3052m-d.pdf) random-phase driver candidate|Allows software-timed whole cycles and later phase testing. Replaces 0.7 zero-cross price proxy. No gate values frozen.|
|Power|[ST BTA16-800SWRG](https://estore.st.com/en/bta16-800swrg-cpn.html) candidate, reviewed surge, overcurrent, thermal and suppression network|Evaluate half-wave current, late factory firing, latching, turn-off and transients. The 600 V driver remains a limiting component.|
|Feedback|Reserve isolated current observation and inhibit diagnostics|Detect unexpected or missed conduction. Does not detect authorization during an inhibited cycle or physically open a failed-short switch.|
|Sensors|Optional protected excitation and pressure input network. Flow receiver unpopulated.|Pressure sensor and hydraulic adapter are external. Neither required to command a timed recipe.|

A custom circuit is worth pursuing if it resolves a measured module limitation, such as ambiguous timing or excessive package size. A copy of the same detector on a PCB will not remove ambiguity. No final BOM, layout, placement or fabrication export until the measured interface and independent review are complete.

## Reference audit and experiment

- [Bambino wiring](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/README.md#wiring) uses one dimmer with timing feedback. [Measured states](https://github.com/rrangnekar/espresso-vibe-flow/blob/fcce2e9ceb0c5afea475c4d30e0ec35eca482b42/docs/machines/breville-bambino.md) show indistinguishable states with the triac inhibited. Its firmware probes at zero. This is a useful precedent for modulation, not evidence for true zero pause with reliable restart.
- [ESP32esso](https://github.com/ArturoManzoli/esp32esso/blob/a936e7d1ee63b9eb2e8c5e9b8b08d0e4763bad4f/hardware/oster-xpert/pump-dimmer-calibration.md) documents phase control on an Oster Xpert. No second Breville model established from that file.

First deliverable for the qualified bench is a synchronized record of machine mode, factory drive, Z-C edges, commanded permits, pump current, delivered water and temperature. Compare stock to full pass, then nonzero densities on the same restriction. Preserve factory pre-infusion and factory termination. Compare steam, purge and physical stop during both passed and skipped cycles. Reject unintended pumping, changed factory stop, thermal faults or undetected mode changes. Do not enable zero-pause resume from ambiguous signals. If two states look identical, obtain independent authorization or remove that feature. A zero command must never contain a probe.

Firmware gap: the existing demo synthesizes machine events. It must gain an edge capture and replay layer and a validated mode classifier before any actuator output. Do not tie AUTH or BREW permanently high. The original controller must always retain electrical authority. No customer disassembly or plumbing.
