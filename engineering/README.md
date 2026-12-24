# VCF125 Lab · engineering 0.6

**Bench development only. No machine connection or fabrication release.** Start with [r0.5](../START_HERE.md), then [decisions, evidence and interface contract](docs/interface.md), [cost basis](docs/sourcing.md), [batch comparison](docs/cost.csv), [verification](docs/validation.md) and [integration](mechanical/integration.md).

## Signal fixture

Open electronics/bench.kicad_pro in KiCad 10 with standard libraries. This is a routed passive test adapter for an off-board XIAO and an already-safe isolated laboratory signal source. Never connect either header to the machine. No isolator, load driver, onboard MCU or appliance connector. Both headers count from the square pad.

|Pin|J1 controller side|J2 lab side|
|---|---|---|
|1|ADC GPIO4|SENSE simulated 0.5–4.5 V via R1|
|2|Logic ground|Fixture return|
|3|REQUEST pulled low by R3|Observe only, undriven|
|4|FLOW GPIO6 optional|Already isolated 3.3 V logic pulses|
|5–7|AUTH, CYCLE, BREW reserved|Unused straight-through, leave open|
|8|VBUS reserved|Leave open, no backfeed|

Use only current-limited bench sources with verified common low-voltage reference. Never drive an unpowered input. C1 and R2 shunt ADC to logic return. No VBUS protection, sensor supply qualification or field ESD protection. ADC range checks cannot detect a stuck plausible sensor. Original meter isolation and pressure supply remain unimplemented.

## Reproduce from engineering/

```sh
g++ -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined tests/sim.cpp -o /tmp/vcf-sim
/tmp/vcf-sim
node tests/ui.js
python3 docs/cost.py
openscad -o /tmp/tray.stl mechanical/tray.scad
kicad-cli sch erc --exit-code-violations electronics/bench.kicad_sch -o /tmp/erc.rpt
kicad-cli pcb drc --schematic-parity --exit-code-violations electronics/bench.kicad_pcb -o /tmp/drc.rpt
```

Optional browser test with Playwright and its Chromium installed uses python3 tests/ui.py. For bench firmware select XIAO ESP32C3 in Arduino ESP32 with USB serial enabled and open firmware/lab/lab.ino. No appliance or switch attached. Serial 115200 prints the random local AP key and IP. Send ? to repeat the key. Join VCF125-Bench and open the printed HTTP address. Edit three whole-second stages with a total up to 60 seconds. RAM only. Serial b simulates brew with immediate handover, x releases. HTTP cannot start a simulation. The phone can disconnect. Reboot discards recipes. Optional bench inputs default off and report raw values only.

The engine expects a qualified full-cycle event at nominal 50 Hz, 18–22 ms simulator tolerance. The demo uses a cooperative clock and can fault under HTTP stalls. No hardware real-time guarantee. Factory state emits no software requests. Profile completion inhibits requests until release. A new shot requires a fresh idle observation. The simulated release is not a validated physical reset. Hardware must supervise missing events independently. No BLE service, sensor control loop, current confirmation, storage, machine HAL or steam passthrough is released.

Next milestone is a donor evidence pack, professional review and measured selection of a switch. Use mechanical/fit.csv and docs/trials.csv. Keep test results tied to revision and serial number.
