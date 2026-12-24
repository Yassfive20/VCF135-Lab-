# P3 • External USB controller using retail boards

D21 supersedes P2.1 packaging, power, signal pins and custom-board procurement. No JLCPCB order. Pressure feedback remains required. Hardware planning only. [Shopping list](parts.csv). Prices checked 24 December 2026, before freight. The previous firmware targets a different device and simulates inputs. No machine firmware or installation approval is implied.

## Architecture

```mermaid
flowchart TD
  USB[External USB supply] --> ESP[NodeMCU ESP32]
  USB --> EX[Protected 5 V sensor lead]
  EX --> PT[Pressure transducer]
  EX -->|AIN2| ADC[DFR1184]
  PT -->|AIN1| ADC
  ADC -->|I2C| ESP
  ESP <-->|Wi-Fi| UI[Phone]
  ESP <-->|Isolated logic boundary| SW[Qualified internal switch assembly]
  OEM[Factory pump drive] --> SW
  SW --> EP[Original EP5]
```

The box contains only the ESP32, terminal base, ADC and protected low-voltage connections. The official dimmer dimensions are 80 × 40 × 40 mm. Internal space is unknown. Do not route switched mains to the external box to solve a fit problem. If the switch cannot be housed safely, stop and revisit the assembly. At no point should the machine supply electronics power.

## Dry bench • user steps

1. Keep the Breville closed and disconnected from this build. Leave the switch module, sensor and all appliance wiring off the bench. Lay out the three boards on an insulating surface.
2. With USB disconnected, align both rows of the ESP32 with the base sockets of matching spacing. Check every pin lines up. Use the ESP32 printed signal names and track the corresponding row to the base. Terminal position numbers are not GPIO numbers. Never force it.
3. Set the DFR1184 to I2C. Record the address from the switch chart on its back. Fit its keyed Gravity lead. If the far end lacks individual male pins, use the FIT0898 lead for the female sockets. No jumper leads for permanent field wiring.
4. Connect by signal using the table. Check VCC and GND before applying power. No direct sensor input to an ESP32 GPIO. Keep AIN1 and AIN2 empty at this stage.

|DFR1184|NodeMCU|
|---|---|
|VCC|3V3|
|GND|GND|
|D/T|D21 / GPIO21|
|C/R|D22 / GPIO22|

5. Connect USB-C to the board and USB-A to a computer for the later software phase. Use one supply at a time. Stop if anything heats unexpectedly. USB enumeration alone does not verify the ADC. No motor should be connected during software testing.
6. Before enclosing, verify device identity, I2C acknowledgement, ground reading, known test voltage on each channel, latency, fresh sample rate and Wi-Fi stability. [DFRobot pin table](https://wiki.dfrobot.com/dfr1184/) and [Joy-IT manual](https://joy-it.net/files/files/Produkte/SBC-NodeMCU-ESP32-C/SBC-NodeMCU-ESP32-C_Manual-FR_2025-01-17.pdf). The ADC module uses its own protocol. Do not assume raw ADS1115 drivers, count scaling or 860 delivered samples per second. Read both channels in the same voltage units. Budget the control loop against measured latency.

## Integrator scope • functional connections only

- Sensor lead: verified 5 V excitation to sensor supply and AIN2, sensor OUT to AIN1, sensor return to analog GND. Installer provides a protected regulated excitation branch with a common low-voltage reference and safe power sequencing. No 5 V via ESP32 GPIO. Monitor rail and calibrate before controlling the pump. Nominal bar = 20 × AIN1/AIN2 − 2 only for approved 10–90% ratiometric sensor and valid samples.
- Switch interface: reserve GPIO18 for qualified timing input and GPIO19 for default-off permit output, subject to boot, isolation and timing tests. The commercial board alone does not verify authorization or provide independent fault cutoff. Preserve factory control and stop. Test mode recognition, stuck switch, reboot, cable disconnect, ambiguous pause, steam, zero and thermal behavior. No intentional probe strokes.
- Installer supplies the keyed appliance-end pump interposer, protected switch, independent supervision and mechanically retained cables. No assumed machine pin numbers. Only verified isolated low voltage may reach the USB box. Do not use the development base as a mains terminal block.
- Pressure: keep original pump inlet and original meter intact. Use a qualified existing pressure port or supported branch after the regulating bypass before the heater. Preserve bypass return, relief and depressurization. Require water-contact documentation for every wetted component. Verify valve and hose seats per [fit table](../P2/interfaces.md). Ignore the old PCB connector and antenna assignments there. Only replace the valve if baseline testing justifies it.
- Contractor handoff: quote all unresolved rows in parts.csv, integration, programming, electrical and hydraulic verification, label and rollback. Validate the [acceptance plan](../docs/validation.md). No user soldering, live testing or plumbing.
