"""One installed position, EUR gross planning cash outlay. No resale credit."""
import csv,sys
fx=.95
tax=1.20
n=2
feeders=8
def model(n,feeders):
    rows=[]
    def line(label,a,b,source):
        rows.append((label,a,b,source))
    line("USB controller / embedded ESP32",4.34*tax,n*3*fx*tax,"Farnell XIAO listing vs $3 module allowance")
    line("Commercial switch / custom switch pair",14.99,n*(2.53+.2006*fx)*tax,"Retail benchmark vs ST proxy plus Lite-On JLC price")
    line("USB-C, regulator, reset, ESD",0,n*2.50*tax,"Included on XIAO / allowance")
    line("Low-voltage conditioning and connectors",4,n*2*tax,"Allowance")
    line("Authorization, cycle, supervision, protection",12,n*7*tax,"Allowance only. No qualified parts list")
    line("Bare PCB lot",0,5*tax,"Allowance for one design")
    line("Setup + stencil",0,(8.18+1.53)*fx*tax,"Economic single side schedule")
    line("Extended feeders",0,feeders*3.07*fx*tax,"Assumed count x published fee")
    line("SMT + manual placement",0,(max(.48,110*.0016)+14*.0164)*n*fx*tax,"Assumed joints and minimum charge")
    line("Hand solder labor",0,3.58*fx*tax,"One order allowance per schedule")
    line("X-ray",0,n*1.64*fx*tax,"Assume one inspected module per board")
    line("Enclosure and mounting",10,10,"One each, allowance")
    line("Reversible harness",10,10,"One each, allowance pending fit")
    line("USB adapter and cable",7,7,"One each, allowance")
    line("Delivery to France",9,18,"Consolidated freight allowance including VAT")
    line("Optional pressure sensor",30,30,"16 bar family proxy, exact variant unresolved")
    line("Optional rated tap, seals, lead",15,15,"Allowance, pending hydraulic approval")
    return rows
if __name__=="__main__":
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['One controller','DIY EUR incl VAT','JLC EUR incl VAT','Basis'])
    rows=model(n,feeders)
    for label,a,b,note in rows:w.writerow([label,round(a,2),round(b,2),note])
    for name,k in [('Electronics and assembly',11),('Delivered without sensor',15),('Delivered with pressure',17)]:
        w.writerow([name]+[round(sum(row[i] for row in rows[:k]),2) for i in [1,2]]+['Subtotal, unrounded inputs'])
    for qty,f in [(2,4),(2,12),(5,8)]:
        w.writerow([f'{qty} assembled, {f} feeders, pressure included','',round(sum(r[2] for r in model(qty,f)),2),'Sensitivity only'])
