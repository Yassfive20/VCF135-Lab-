# Switching and landed cost · r0.6

Prices retrieved for screening on 24 December 2026. Catalogue snapshots can be stale and stock is not allocated. All items are on hold.

|Candidate|Evidence and cost basis|Decision|
|---|---|---|
|A commercial Omron G3NA-210B DC5-24|[Farnell 1181259](https://fr.farnell.com/omron-industrial-automation/g3na-210b-dc5-24/relais-statique-10a/dp/1181259) €36.60 gross, English listing showed 613 available. Panel, zero-cross, 5–24 V control.|Cost comparator only. Requires suitable driver and protected mechanical mounting. M6 half-wave risk, minimum load, release and idle leakage unresolved. No direct GPIO drive.|
|B/C custom ST BTA16-800SWRG|[2849628](https://fr.farnell.com/stmicroelectronics/bta16-800swrg/triac-16a-800v-to-220abins/dp/2849628) €2.53 ex VAT, 179 shown. [LCSC C2970357](https://www.lcsc.com/product-detail/C2970357.html) snapshot only three, insufficient for five.|800 V triac candidate. A current rating does not prove latching, safe commutation, gate margin or thermal performance.|
|B/C optical driver onsemi MOC3063-M|[1471018](https://fr.farnell.com/on-semiconductor/moc3063-m/optocoupleur-e-s-triac-6-dip/dp/1471018) older snapshot €0.968 ex VAT and 318 shown. Reprice first.|600 V zero-cross driver limits the pair's blocking margin. M6 applies. Lite-On MOC3063S-TA1 [C77950](https://www.lcsc.com/product-detail/C77950.html) is an SMT comparison, different package. Neither qualified.|
|All routes Seeed 113991054|[4060379](https://fr.farnell.com/seeed-studio/113991054/carte-developpement-risc-carte/dp/4060379) €4.34 ex VAT, 1571 shown.|Preassembled Wi-Fi/BLE bench module. Include antenna and USB access in fit review. BLE not implemented.|

A uses a separate commercial switch inside the external box. B models one external PCBA with custom power stage. C models separate external controller and internal power PCBA. If half-wave behavior rejects zero-cross, request an application-reviewed actively controlled bidirectional switch comparison before freezing the driver. Do not silently substitute random phase control.

## Estimate trace

Run python3 docs/cost.py from engineering. cost.csv holds batch totals and per-unit costs. The €3.498 custom pair excludes the rest of the circuit. No JLC placement availability has been established. Model uses French distributor prices as proxies for procurement, not a simultaneous purchase of JLC and distributor parts.

[JLC economic schedule](https://jlcpcb.com/help/article/pcb-assembly-price) in USD per design uses 8.18 setup, 1.53 stencil, 3.58 hand labour, 3.07 per extended feeder, 0.0016 per SMT joint and 0.0164 per manual joint. Assume $0.48 minimum SMT charge per board. Two designs for C. Assume €0.95/USD, 20% VAT, €5 bare boards per design batch, €18 consolidated France freight and €7 parts delivery. Model assumes economic eligibility at requested quantities. Minimum order, standard service, consignment, fixture, excess parts, import handling and inspection can change it.

|Assumed per route|A|B|C|
|---|---:|---:|---:|
|Extended feeders|3|5|6|
|SMT / hand joints per set|48 / 16|72 / 25|80 / 32|
|Support electronics including protection and isolation €|8|11|14|
|Housing / harness €|12 / 15|12 / 15|13 / 10|
|Assembly outside PCBA €|7|6|9|

Add €6 USB, €10 routine test and 10% rework reserve on hardware and PCBA per set. Every €10 ex VAT added to harness increases gross unit cost by €13.20 with reserve. B's advantage over C disappears with about €12.84 extra external protection per set at two or €6.66 at five. Excludes professional development, qualification, installation, optional sensors and hydraulic work. No validated €30–50 option. Legacy H01 plus H04 alone adds an illustrative €22.95–32.95 before freight, subject to complete reselection.

For actual RFQ freeze exact MPN and package, JLC stock, alternate approval, feeder class and DNP list. Reconcile designators and placement origin, side and rotations with assembly drawing. Check drill and cutouts in independent viewer. Price both quantities with delivery and tax, record quote IDs and expiry. Review cost again before ordering. [JLC requirements](https://jlcpcb.com/help/article/pcb-assembly-faqs).
