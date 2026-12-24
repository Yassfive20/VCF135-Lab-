# VCF125 · One prototype, two build routes · 0.7

Decision D15, 24 Dec 2026. Compare one physical controller from a clean start. Module assembly costs about €68 less in this scenario. The second assembled custom PCB is a spare with no cash credit. No fabrication approval, quotation or order. Both approaches depend on a professionally qualified pump interface. These are engineering interface schematics with component-level low-voltage networks. The grouped blocks have no approved physical pinout. They cannot be transferred directly to a PCB or used as machine wiring instructions.

|Gross planning subtotal, France|Modules|JLCPCB|
|---|---:|---:|
|Electronics with supervision allowance|€36.20|€40.97|
|Bare boards and assembly services|—|€54.51|
|Box, harness and USB|€27|€27|
|Freight|€9|€18|
|Without pressure measurement|€72.20|€140.48|
|Optional transducer and installation materials|€45|€45|
|Total with pressure|€117.20|€185.48|

See [all line items](cost.csv) and [editable calculation](cost.py). Run python3 cost.py to recalculate. Totals use unrounded inputs. A commercial module and the custom switching parts are alternative costs, never both. Optional flow and valve modifications excluded. Reuse an approved USB adapter and cable to subtract €7 from either total. If the €12 DIY supervision allowance becomes €30, the difference falls to about €50. A €68 higher labor bill on DIY relative to JLC would consume the apparent savings. Conversely a PCB respin increases custom cost. Neither price includes design, tools, rework, programming labor, professional installation, pressure calibration, safety tests or import handling. No user soldering assumed as a capability. Request a separate assembly and installation price from a professional for each.

## 1 · Prebuilt modules

[KiCad source](modules.kicad_sch) · [Net table](modules-nets.csv)

![Prebuilt modules](modules.png)

- Specify a preassembled XIAO ESP32-C3 with headers, USB power and local firmware. Confirm header assembly is included or obtain a labor quote. The price proxy is the bare development board. Use a professionally terminated low-voltage carrier for the pressure network and interconnect. The existing [bench PCB](../electronics) implements R1–R3 and C1 only, with different header references. It is not a mandatory additional PCB order.
- X1 groups commercial switch, sensing and safety functions. A dimmer with only DIM and zero-cross pins does not by itself provide the other signals. Select one power modulator, no extra dimmer in series. Obtain evidence that it can tolerate the actual factory drive and suppress full cycles with an inductive half-wave load. Reject a design requiring an independent pump feed.
- Have the integrator validate isolation, inhibition, mode recognition, stop and stock operation. Only then specify the mating harness and box. A consumer plug-in kit is not yet available.

## 2 · Single custom populated PCB

[KiCad source](jlc.kicad_sch) · [Net table](jlc-nets.csv)

![Single-board study](jlc.png)

- U1 replaces the development board. J1 groups USB-C sink, protection and programming. Provide separate CC pull-downs, data-line protection, regulator decoupling to its eventual datasheet, reset access, boot strap checks and antenna keepout. Check supply headroom during radio transmission. X4 requires a protected excitation supply for the selected sensor. Verify ADC and rail accuracy before pressure conversion.
- X1 is proposed on the same board. Separate the hazardous region from all USB, antenna, sensor and user areas. The ST triac and Lite-On driver in the cost model are price proxies only. The driver is zero crossing, and the EP5 diode makes that choice unresolved. No insulation or switching design is released. If safe separation or a protected machine cable is infeasible, reject this architecture.
- After engineering signoff, freeze the footprint BOM and placement side, run product ERC/DRC and independent review, then submit Gerbers, drills, BOM and CPL for a price with two assembled boards. Confirm service class, attrition, X-ray, manual placements, minimum board lot and France checkout tax. Assembly does not include housing, harness, firmware, hydraulic work or appliance certification.

## Shared signal contract

|Net|XIAO / MINI pad|Purpose|
|---|---|---|
|ADC|D2 / 18|Optional 0.5–4.5 V bench signal through 12k and 10k divider. 100 nF low pass. Approx. 0.227–2.045 V at GPIO4. Verify surge protection and open/short faults.|
|FLOW|D4 / 20|Optional isolated open-drain receiver, 10k pull-up to 3.3 V. No direct connection to OEM meter.|
|REQUEST|D1 / 6|Proposed GPIO3 full-cycle permit with 10k default low. Hardware must expire stale permits.|
|AUTH|D3 / 19|Isolated upstream authorization, observable even while skipping.|
|CYCLE|D5 / 21|Qualified timing reference. Reject ambiguity about active half-cycle.|
|BREW|D10 / 16|Validated factory brew classification. Preserve factory pre-infusion until independent handover.|
|HEALTH|Outside MCU|X5 placeholder for independent inhibit, current mismatch handling and supervision. Must be expanded before circuit freeze.|

All named ground connections are low-voltage logic returns. OEM terminals on X2 are functional boundaries only. No raw mains or unknown sensor return can be connected to the MCU. Timed control omits X3, X4 and the pressure network, and can omit meter observation. The pressure option measures pressure only after calibration. It does not imply closed-loop control. The current [firmware](../firmware/lab) has no physical output and cannot operate either assembly.

KiCad 10 exported 16 and 24 logical nets. Run python3 verify.py to regenerate the two tables and check endpoint counts, selected MCU assignments and boundaries. Symbol pins are passive abstractions, so these checks cannot certify direction, safety or physical connectivity. Apply the [professional validation plan](../docs/validation.md) to either route.

## Price and design sources

- [JLC minimum](https://jlcpcb.com/blog/build-first-custom-pcba) and [assembly fees](https://jlcpcb.com/help/article/pcb-assembly-price). Assume one Economic design, single side, two boards assembled, eight extended feeders, 110 SMT and 14 manual joints per board, one inspected package each. Bare PCB lot €5 ex VAT assumed. €0.95/USD and 20% VAT are scenario inputs. €4.34 XIAO and €2.53 ST ex VAT from [earlier sourcing record](../docs/sourcing.md). No double VAT on gross inputs.
- [JLC C2838502](https://jlcpcb.com/partdetail/ESP32-C3-MINI-1-N4/C2838502) extended module, $3 budget per board. [Lite-On C77950](https://jlcpcb.com/parts/2nd/Optoisolators/Triac_SCR_Output_Optoisolators_3200) extended, $0.2006 snapshot. No procurement commitment. ST distributor proxy assumes availability without extra consignment overhead.
- [Commercial module benchmark](https://smartfactory24.com/en/products/ac-licht-lampe-und-motor-dimmer-modul-1-kanal-3-3-v-5v-logic-ac-50-60h-220v) €14.99 gross listed for 220 V. No 230 V EP5 approval inferred. [Omron application warning](https://www.ia.omron.com/product/cautions/18/safety_precautions.html).
- [Seeed pin assignments](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/) and [Espressif table 3-1](https://documentation.espressif.com/esp32-c3-mini-1_datasheet_en.pdf). [Sensata 116CP family](https://www.sensata.com/sites/default/files/a/sensata-116cp%20series-water%20pressure%20sensor-datasheet.pdf) includes a 16 bar range. €30 is an allowance only. Confirm exact SKU, pressure transients, media, temperature, potable rating and connection before selection.
