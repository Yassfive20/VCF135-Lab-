# Implementation brief · VCF125 Lab P3.1

Work from https://github.com/Yassfive20/VCF135-Lab-/tree/main and read the illustrated README first. The appliance is a Breville Mini Barista VCF125 with an owner-reported ULKA EP5 230 V. The historical branch archive-advanced preserves alternative designs and older requirements. D22 supersedes the earlier mandatory pressure channel.

## First deliverable

Qualify the USB-only bench simulator on the Joy-IT SBC-NodeMCU-ESP32-C. Keep the appliance disconnected. Record board revision, Arduino core version, board selection, successful upload and serial output. Test the local interface at phone and desktop widths. Confirm three-stage save, 21 seconds and 690 requests at defaults, release mid-stage, fault on timing loss, no restart while held and reset to defaults. Reproduce in the repository root with these host checks.

```sh
g++ -std=c++17 tests/sim.cpp -o /tmp/vcf125-test && /tmp/vcf125-test
node tests/ui.js
python tests/ui.py
```

The last check requires Playwright with Chromium installed. Engine and Node tests passed during publication. Browser rendering, Arduino build, physical fit and operation remain unverified. The current loop shares timing with HTTP. Log jitter under polling before moving timing to a dedicated event source. Serial b synthesizes authorization, brew and handover together. No GPIO drives an appliance.

## Before any appliance connection

1. Have a qualified technician document the actual VCF125 board revision, pump label, factory protection, both connector faces with latch orientation, dimensions and wire routing. The supplied BES870 image is comparison evidence only.
2. Establish original drive behavior during startup, pre-infusion, brew, stop, hot water and steam. Prove that brew authorization and handover can be distinguished. If they cannot, keep output disabled. Pump activity alone is insufficient.
3. Evaluate an enclosed reversible internal interposer with independent inhibition. The machine alone supplies pump energy. Require independent qualified review of isolation, switching compatibility with the actual load and OEM drive, fault behavior, thermal limits, strain relief, moisture and enclosure. No module is approved. Never assume factory ground is USB-safe.
4. Keep the external box USB powered. D18 timing input and D19 request output are proposals. Verify logic levels, supply budget, connector mapping and isolation. Decide how to convey authorization and faults before defining cable count. Preserve factory pre-infusion and stop priority. Resolve handback, USB loss, stuck switch and reset before enabling output. Zero and completion in simulation confer no physical cutoff.
5. Produce photographed or measured mating views for each approved plug, keyed cable part numbers, continuity table, installed routing and inspection record. Show the owner only external plug-in steps. Leave all internal work to the technician. No soldering or plumbing by the owner.

Keep the factory flowmeter and hydraulic circuit intact. No pressure sensor, Bluetooth scale or pressure estimates. Record decisions, evidence and test results against each revision. Do not release machine wiring until the interface and independent safety review are documented.
