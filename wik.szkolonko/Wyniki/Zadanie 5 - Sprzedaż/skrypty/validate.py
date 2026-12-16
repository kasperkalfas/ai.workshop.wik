import json,sys
from collections import defaultdict
d=json.load(open(sys.argv[1])); rows=d['rows']
bad=0
for r in rows:
    if abs(r['netto']+r['vat']-r['brutto'])>0.02: bad+=1; print('NVB',r)
    if r['cena'] is not None and r['cena']!=0 and abs(r['ilosc']*r['cena']-r['netto'])>max(1,abs(r['netto'])*0.01) : print('QxC',r['asort'],r['rok'],r['mies'],r['gmina'],r['grupa'],r['ilosc'],r['cena'],r['netto'])
# subtotal checks
agg=defaultdict(lambda:[0,0,0,0])
for r in rows:
    for k in [('P',r['asort'],(r['rok'],r['mies']),None,None),('G',r['asort'],(r['rok'],r['mies']),r['gmina'],None),('R',r['asort'],(r['rok'],r['mies']),r['gmina'],r['grupa_s'])]:
        a=agg[k]; a[0]+=r['ilosc'];a[1]+=r['netto'];a[2]+=r['vat'];a[3]+=r['brutto']
mism=0
for t,a,p,g,gr,vals in d['subt']:
    k=(t,a,tuple(p),g,gr); s=agg.get(k)
    q,n,v,b = (vals if len(vals)==4 else [None]+vals)
    if s is None or abs(s[1]-n)>0.05 or abs(s[3]-b)>0.05 or abs(s[0]-q)>0.01: mism+=1; print('SUB',k,vals,s)
print('rows',len(rows),'subtotals',len(d['subt']),'mismatch',mism)
