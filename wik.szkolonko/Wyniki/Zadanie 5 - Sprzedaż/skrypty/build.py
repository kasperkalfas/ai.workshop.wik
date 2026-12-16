import json
from collections import defaultdict
def norm(s): return s.replace('w ','w').replace('Turaw a','Turawa') if s else s
GM={'Opole - miasto':'Opole - miasto','Komprachcice - gm. w iejska':'Komprachcice','Prószków - gm. miejsko-w iejska':'Prószków',
    'Turaw a - gm. w iejska':'Turawa','Dąbrow a - gm. w iejska':'Dąbrowa','Izbicko - gm. w iejska':'Izbicko',
    'Tarnów Opolski - gm. w iejska':'Tarnów Opolski','Łubniany - gm. w iejska':'Łubniany','<PUSTE>':'<PUSTE>'}
def kat(gr):
    if gr.startswith('Hurt'): return 'Hurt'
    if 'indywidualni' in gr: return 'Indywidualni'
    if 'uspołecznieni' in gr: return 'Uspołecznieni'
    if 'przemysł' in gr: return 'Przemysłowi'
    if gr=='Deszczówka': return 'Deszczówka'
    return 'Brak grupy'
MEDIA={'Dostarczenie wody':('Woda','m3'),'Abonament woda':('Woda','abonament'),'Odprowadzenie ścieków':('Ścieki','m3'),'Abonament ścieki':('Ścieki','abonament'),'Odprowadzenie wód opadowych':('Wody opadowe','m3')}
def ty(y,m):  # rok taryfowy VIII-VII
    s = y if m>=8 else y-1
    if (y,m) > (2026,7): return 'VIII-X 2026 (poza zakresem)'
    return f'VIII {s} - VII {s+1}'
def load(f, src):
    out=[]
    for r in json.load(open(f))['rows']:
        g=GM[r['gmina']]; k=kat(r['grupa'])
        med,typ=MEDIA[r['asort']]
        out.append(dict(zrodlo=src, asort=r['asort'], media=med, typ=typ, rok=r['rok'], mies=r['mies'], rok_tar=ty(r['rok'],r['mies']),
            gmina=g, grupa_pdf=r['grupa'], kategoria=k, cena=r['cena'], ilosc=r['ilosc'], netto=r['netto'], vat=r['vat'], brutto=r['brutto']))
    return out
A=load('a.json','a'); B=load('b.json','b')
def taryfa(r):
    if r['media']=='Wody opadowe': return 'Poza zad. 5 – wody opadowe'
    if r['kategoria']=='Hurt': return 'Poza zad. 5 – hurt'
    g=r['gmina']
    if g in ('Opole - miasto','Komprachcice','Prószków'): return 'Opole'
    if g=='Turawa': return 'Turawa'
    if g in ('Izbicko','Tarnów Opolski'): return 'Poza zad. 5 – Aglomeracja Tarnów Opolski'
    return 'Poza zad. 5 – nieprzypisane (<PUSTE>)'
for r in A: r['taryfa']=taryfa(r)
for r in B: r['taryfa']='Prószków'
# odjęcie b od a: wiersze ujemne z b przypisane do taryfy Opole (gmina Prószków)
neg=[]
for r in B:
    n=dict(r); n['zrodlo']='a minus b'; n['taryfa']='Opole'
    for k in ('ilosc','netto','vat','brutto'): n[k]=-r[k]
    neg.append(n)
ALL=A+neg+B
# kontrola: po odjęciu żadna kombinacja okres/asort/grupa/cena dla gm. Prószków nie powinna być ujemna istotnie
chk=defaultdict(lambda:[0,0])
for r in A+neg:
    if r['gmina']=='Prószków':
        k=(r['rok'],r['mies'],r['asort'],r['grupa_pdf'],r['cena']); chk[k][0]+=r['ilosc']; chk[k][1]+=r['netto']
negs=[(k,v) for k,v in chk.items() if v[1]<-0.005 or v[0]<-0.05]
# compare b vs a source signs: b row should exist in a
ka={(r['rok'],r['mies'],r['asort'],r['grupa_pdf'],r['cena']) for r in A if r['gmina']=='Prószków'}
missing=[ (r['rok'],r['mies'],r['asort'],r['grupa_pdf'],r['cena']) for r in B if (r['rok'],r['mies'],r['asort'],r['grupa_pdf'],r['cena']) not in ka]
print('ujemne po odjęciu:',len(negs)); [print(' ',x) for x in negs[:20]]
print('wiersze b bez odpowiednika w a:',len(missing), missing[:10])
json.dump(ALL, open('all.json','w'), ensure_ascii=False)
