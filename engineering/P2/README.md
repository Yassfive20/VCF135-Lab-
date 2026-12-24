> Superseded by [P3 external USB controller](../P3/README.md). Historical design only.

# P2.1 • Integrated antenna and drinking-water review • D20

**Procurement hold.** The previous 116CP sensor is withdrawn. See [hydraulic and harness drawing](interfaces.md). All older price totals that included 116CP are obsolete.

Supersedes P1 and D17–18 for architecture and sourcing. The user values a permanent professional installation and accepts a potential €80 hardware premium for integration. It is not approval to spend. No order, manufacturing release or installation authorization.

**One internal assembled PCB. Mandatory pressure sensor. One closed appliance.** Preserve OEM power, controller, steam, temperature control and start/stop. The ESP32 logic still runs from an external certified USB source with a retained low-voltage cable. The machine is therefore not cable-free. No auxiliary pump feed or remote start. No user assembly. Secure the board inside an insulating enclosure in a dry verified location. No dimensions assumed. No XIAO, commercial dimmer or separate ADC breakout to purchase.

[Procurement list](parts.csv) • Each item is per finished machine. E02–E05 are included in E01. No picking list is a placement BOM. Do not send the old passive bench design to JLCPCB.

## Board partition

- [ESP32-C3-MINI-1-N4X](https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.pdf) with PCB antenna. No separate coax or visible antenna. Confirm casing clearance and RF test. Use local Wi-Fi.
- [ADS1115IDGSR](https://jlcpcb.com/partdetail/TexasInstruments-ADS1115IDGSR/C37593) on the board reads pressure and sensor excitation through matched attenuation networks. Use the same input range and verify input limits, sensor loading, filtering, settling, noise and radio interference. The channels are sequential. Reject stale or unstable pairs. The [nominal decoder](pressure.hpp) assumes equal scales, verified excitation and settled conversions. The 5 V output span 0.5–4.5 V implies 0.25 V/bar. At 9 bar expect 2.75 V before conditioning. Calibrate to an independent reference at the tap. Sensor error ±1.5% of supply typical corresponds to about ±0.30 bar before ADC, thermal and reference error. The ideal decoder rejects ratios outside nominal span, so validate offset tolerance and zero handling before integration. Host tests cover 697 ideal points and six invalid inputs. No machine-control integration yet.
- Isolated timing, bounded modulation, current diagnostics and independent inhibition require measured waveform and qualified fault review. Keep full-cycle density control as baseline. No modulation if mode classification unresolved. No automatic probe strokes. Timed control remains a separate mode, never a silent fallback after sensor failure.

## Hydraulic design and fit gates

Preferred functional arrangement subject to tracing actual routing: EP5 outlet → U703 pump inlet. U703 pressure outlet → supported pressure tap → existing high-pressure line toward thermoblock. U703 return → verified low-pressure reservoir return. Sensor measures the tap before heating, not puck pressure. Factory safety relief, non-return, priming and depressurization functions must survive. No three-way electrical solenoid substitution.

- [EP5 catalogue example](https://www.espresso.co.nz/parts-care/ulka-ep5-espresso-machine-vibration-pump-out-1-8-bspf-in-6mm-48w-50hz-230v/) lists 1/8 BSP female. Match actual pump variant, straight/taper thread, engagement depth, seat and seal. Reject mismatch or side loads on plastic. Do not force a nominal thread match.
- [U703](https://www.drtradingshop.nl/en_GB/a-66162650/spare-parts-isomac-e61/adjustable-over-pressure-valve-pump/) is a three-port adjustable bypass kit sold as loose parts. 1/8 BSP male inlet, 1/8 BSP female through outlet and hose return. Axial length 44 mm including thread, height 65 mm. Measure real installed projection, width, rotational clearance, service access, downstream fitting length, tubing bend and hot clearances. Professional assembly and calibration required. Keep OEM three-port valve if suitable and adjustable. U703 replaces MC097 as preferred replacement, pending confirmation of ratings and dynamic bypass capacity.
- [Sensata 126CP](https://www.sensata.com/sites/default/files/a/sensata-116cp%20series-pressure%20sensor-datasheet.pdf) drinking-water option only. See interface drawing for supplier confirmation and sensor lead.

## Release and price

Water-contact approval and fit pending for U703 and every wetted component. No approved purchase list or revised total until these are resolved.

Before layout obtain measured mechanical envelope, OEM mating parts and synchronized drive captures from a professional donor. Verify thermal, RF, electrical, hydraulic and protection requirements. Complete schematic, exact BOM, independent review, routed layout and manufacturing checks. Quote the actual Gerbers, drills, BOM and CPL with France delivery. Obtain separate installation and calibration pricing. Preserve [P1 comparison tests](../PROTOTYPE_FREEZE.md) and [validation plan](../docs/validation.md). Stop if the internal enclosure cannot be safely accommodated.
