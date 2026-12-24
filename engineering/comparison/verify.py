import csv, subprocess, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
for name in ['modules','jlc']:
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'nets.xml'
        subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',str(path),name+'.kicad_sch'],check=True)
        nets={n.get('name').lstrip('/'):sorted(p.get('ref')+'.'+p.get('pin') for p in n.findall('node')) for n in ET.parse(path).findall('nets/net')}
    assert all(len(p)>=2 for p in nets.values())
    pins=['D2','D4','D1','D3','D5','D10'] if name=='modules' else ['18','20','6','19','21','16']
    for net,pin in zip(['ADC','FLOW','REQUEST','AUTH','CYCLE','BREW'],pins):
        assert 'U1.'+pin in nets[net]
    assert set(nets['ADC'])=={'C1.1','R1.2','R2.1','U1.'+pins[0]}
    assert set(nets['SENSE'])=={'R1.1','X3.B'}
    assert set(nets['EP5_PATH'])=={'X1.I','X2.B'}
    assert set(nets['OEM_DRIVE'])=={'X1.H','X2.A'}
    with open(name+'-nets.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['Logical net','Drawing terminals only'])
        for n,p in sorted(nets.items()):w.writerow([n,' '.join(p)])
    print(name,len(nets),'nets checked')
