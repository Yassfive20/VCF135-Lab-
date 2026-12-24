"""Planning scenario in EUR ex VAT unless noted. Edit assumptions before use."""
import csv,sys
fx=.95 # EUR per USD scenario
vat=.20
mcu=4.34
pair=2.53+.968
ssr=36.60/(1+vat)
# switch, boards, extended feeders, SMT joints, manual joints, support electronics,
# housing, harness, subassembly labour. All except switch are sensitivity assumptions.
routes={'A external SSR':(ssr,1,3,48,16,8,12,15,7),
        'B external custom':(pair,1,5,72,25,11,12,15,6),
        'C internal custom':(pair,2,6,80,32,14,13,10,9)}
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['route','quantity','switch_each','pcba_batch','shipping_batch','other_each','test_rework_each','VAT_batch','gross_batch','gross_each'])
for route,(switch,boards,feed,smt,hand,support,case,cable,labor) in routes.items():
    for n in (2,5):
        # Economic model, minimum SMT charge conservatively applied per board.
        pcba=fx*(boards*(8.18+1.53+3.58)+feed*3.07+n*(max(.48*boards,smt*.0016)+hand*.0164))+5*boards
        ship=18+7 # consolidated PCBs to France plus domestic parts
        other=mcu+support+case+cable+labor+6 # includes USB adapter
        test=10+.1*(switch+other+pcba/n) # routine bench time + reserve
        net=pcba+ship+n*(switch+other+test)
        w.writerow([route,n]+[f'{x:.2f}' for x in (switch,pcba,ship,other,test,net*vat,net*(1+vat),net*(1+vat)/n)])
