# P3.1 • Timed pump profiling without sensors

D22 supersedes the mandatory pressure channel in D21. [Current shopping list](parts.csv). No pressure transducer, ADC, sensor harness, pressure tee or Bluetooth scale. Keep OEM meter and hydraulics intact for baseline tests. Valve work remains separate. No JLCPCB order. Historical firmware is simulation only.

## External box

One USB-powered Joy-IT ESP32 with fitted headers on the SBC-ESP-BO1 terminal base. €22.10 for the pair, €31.39 if adding the listed charger and data cable, before freight, box, switching and installation. With USB disconnected, match header spacing and align both rows with the sockets before seating the board. Connect USB-C to the board and USB-A to a computer for future programming. No pump or machine connection for bench software work.

## Control contract

A local web page selects a sequence of duration and requested cycle percentage. Start only from verified factory brew authorization and handover after pre-infusion. Execute locally. Factory stop overrides every stage. No autonomous start or resumed shot after loss of authorization. Exclude true pause and automatic recipe-end cutoff until factory behavior and safe handback are established.

At nominal 50 Hz, 5 seconds at 60% requests 150 of 250 full-cycle opportunities assuming continuous authorization. Record elapsed profile time, requested density, software request count and faults. Do not equate requests to confirmed strokes or display bar, mL/s, yield or predicted weight. An optional manual tasting note can be associated with the recipe.

## Commissioning

Keep the commercial switching module inside a professionally reviewed protected assembly. Use an isolated low-voltage interface to the external controller. Require the previous electrical, thermal, timing and stop tests before any appliance operation. Use temporary professional reference instruments at commissioning to characterize behavior at several restrictions, without a permanent water tap. Establish the safe operating range before allowing profile edits. No installation or purchase approval for the power stage.
