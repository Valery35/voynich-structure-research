"""Check the label locations in the two IVTFF files. Run with their directory as argv[1]."""
import sys,re
from pathlib import Path
terms={'otedy':['75v.54','77r.3','84r.8'],'otoly':['75v.37','84r.11']}
print('source','locus','reading',sep='\t')
for filename in ('ZL3b-n.txt','IT2a-n.txt'):
    lines=(Path(sys.argv[1])/filename).read_text(encoding='latin1').splitlines()
    for word,addresses in terms.items():
        for address in addresses:
            matches=[l for l in lines if l.startswith('<f'+address+',')]
            assert len(matches)==1
            reading=re.sub('<[^>]*>','',matches[0]).strip()
            assert reading==word,(address,reading)
            print(filename,'f'+address,reading,sep='\t')
