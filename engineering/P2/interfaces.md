# P2.1 • Hydraulic and sensor interface drawing

Concept for a qualified integrator, no installation release. No customer disassembly. Circuit routing on the actual VCF125 must be traced.

```mermaid
flowchart TD
 A[Original tank and inlet circuit] -->|F1 original suction line| B[EP5]
 B -->|F2 pump discharge| C[Three-port regulating OPV]
 C -->|F3 pressure outlet| D[Supported flow-through tee before heater]
 C -->|F4 bypass| E[Original return destination to verify]
 D -->|F5 original pressure line| F[Thermoblock]
 D -->|F6 pressure port| G[126CP transducer]
 G -.->|Preassembled lead| H[J_PRESS on internal PCB]
```

|Point|Preferred solution|Release condition|
|---|---|---|
|F1|Keep the original pump inlet hose and meter. No adapter planned.|[Typical EP5](https://www.espresso.co.nz/parts-care/ulka-ep5-espresso-machine-vibration-pump-out-1-8-bspf-in-6mm-48w-50hz-230v/) lists 6 mm inlet. Do not infer a 6 mm hose bore.|
|F2|Prefer existing adjustable OEM regulator if suitable. Otherwise [U703](https://www.drtradingshop.nl/en_GB/a-66162650/spare-parts-isomac-e61/adjustable-over-pressure-valve-pump/) male 1/8 BSP to nominal EP5 female 1/8 BSP, zero adapters only if confirmed.|Gauge thread form, parallel/taper, engagement, seat, pressure rating and plastic port loading. No improvised thread conversion. Verify 44 mm axial length including thread and 65 mm height with actual orientation.|
|F3|Valve female 1/8 BSP to compatible male end of a supported pressure connection. Prefer a short rated flexible link where stacking would load the pump.|Exact thread and sealing details must match. Allow bend, restraint and movement.|
|F4|U703 return barb accepts supplier-listed 4×7 or 5×8 mm silicone return tubing. Keep OEM destination if validated.|Measure both ends. Select one continuous rated hose when possible. If ends differ require an approved matched transition and retention. Never assume a tee at F1. Never use return tubing on the pressure line.|
|F5|Tee through outlet accepts existing removable hose fitting or an exact reproduction of its original seat.|Measure hose ID, OD, ferrule, clip groove, insertion depth, seal and thread. No assumed push-fit.|
|F6|Prefer an existing documented pressure test port in this hydraulic zone if present. Otherwise use supported through tee with G1/4 female sensor port and exact sealing land.|Keep branch short, drainable and cleanable. Check for stagnant pockets. Verify pre-heater location including hot soak, steam and cleaning. Pressure is local line pressure.|

## Sensor and cable

[Sensata ordering table](https://www.sensata.com/sites/default/files/a/sensata-116cp%20series-pressure%20sensor-datasheet.pdf) identifies drinking water options in 126CP and 127CP only. Request **126CP31-M16S3-50** as a derived configuration, not a confirmed stocked SKU. Ask manufacturer to confirm 5 V ratiometric, G1/4, 3-pin RAST 2.5 standard key, sealed gauge 16 bar, 0.5–4.5 V, wetted materials and exact water approval with permitted temperature. Series operating limit 2–90 °C does not establish approval for hot drinking water. Do not substitute 116CP. No certificate means no purchase.

One preterminated lead with sensor-specific plug and [JST PH](https://www.jst-mfg.com/product/index.php?lang=en&series=199) PHR-3 at PCB end. JLC fits [S3B-PH-SM4-TB](https://jlcpcb.com/partdetail/JST-S3B_PH_SM4TB/C20089272). The different connectors do not mate directly. J_PRESS assignment on the proposed board only: 1 protected sensor +5 V, 2 logic return, 3 analog output to protected attenuation and ADC. Sensor end mapped by function after receiving keyed mating drawing. Verify continuity and polarity before powering. Secure both ends and test for vibration. No loose jumpers. There is no released PCB with this header yet.

## Evidence required before ordering

For sensor, OPV, fittings, all seals, hoses and any wetted joint material obtain traceable exact-part documentation covering the intended water/food contact, pressure, temperature and cleaning cycle. Verify applicability for France. Include brass alloy and lead migration, elastomer and lubricant declarations. Reference [EU food-contact framework](https://eur-lex.europa.eu/eli/reg/2004/1935/2021-03-27/eng). Supplier category names and pressure ratings alone cannot establish suitability.

Antenna stays on module. Follow [Espressif placement guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/pcb-layout-design.html), avoid shielding and wet/hot zones. Confirm Wi-Fi with machine closed at 3 m, full reservoir and during pump and steam operation. No exterior change approved. Hidden existing cable path for USB remains to be verified.
