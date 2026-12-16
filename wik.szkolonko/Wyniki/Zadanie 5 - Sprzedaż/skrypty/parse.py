import re, sys, json
MONTHS = {'styczeń':1,'luty':2,'marzec':3,'kwiecień':4,'maj':5,'czerwiec':6,'lipiec':7,'sierpień':8,'wrzesień':9,'październik':10,'listopad':11,'grudzień':12}
ASORT = {'dostarczeniewody':'Dostarczenie wody','odprowadzenieścieków':'Odprowadzenie ścieków',
         'abonamentwoda':'Abonament woda','abonamentścieki':'Abonament ścieki','odprowadzeniewódopadowych':'Odprowadzenie wód opadowych'}
SKIP = re.compile(r'Strona \d|Raport w|^WiK Opole|Oleska|45-222|Ce na|ne tto|cena netto\'|lblGrupa')
def num(s):
    s = s.replace(' ','').replace(',','.')
    return float(s)
NUMTOK = re.compile(r'-?\d{1,3}(?: \d{3})*(?:,\d+)?')
def split_line(line):
    # label = text up to first run of >=2 spaces followed by number
    m = re.match(r'^( *)(.*?)\s{2,}(-?\d.*)$', line)
    if not m: return None
    ind, label, rest = len(m.group(1)), m.group(2).strip(), m.group(3)
    toks = []
    for ch in re.split(r'\s{2,}', rest.strip()):
        f = NUMTOK.findall(ch)
        if ''.join(f).replace(' ','') != ch.replace(' ',''): raise ValueError(f'bad chunk {ch!r} in {line!r}')
        toks += f
    return ind, label, toks
def parse(path):
    rows=[]; subt=[]; asort=None; period=None; gmina=None; grupa=None
    totals={}
    for raw in open(path, encoding='utf-8'):
        line = raw.rstrip('\n')
        if not line.strip() or SKIP.search(line): continue
        nos = line.replace(' ','').lower()
        hm = re.match(r'^(.*?)ilość$', nos)
        if hm and hm.group(1) in ASORT:
            asort = ASORT[hm.group(1)]; continue
        if asort is None: continue
        if nos.startswith('razem'):
            sp = split_line(line); key = sp[1].replace(' ','') if sp else nos
            totals[key] = [num(t) for t in sp[2]] if sp else None
            continue
        sp = split_line(line)
        if not sp: continue
        ind, label, toks = sp
        lab = label.replace(' ','').lower()
        pm = re.match(r'^([a-ząćęłńóśźż]+)(\d{4})$', lab)
        if pm and pm.group(1) in MONTHS and ind < 9:
            period = (int(pm.group(2)), MONTHS[pm.group(1)]); gmina=grupa=None
            subt.append(('P',asort,period,None,None,[num(t) for t in toks])); continue
        if ind in (8,9,10,11):
            gmina = re.sub(r'\s+',' ',label.replace('w ','w').replace('Turaw a','Turawa')) ; gmina=label
            subt.append(('G',asort,period,gmina,None,[num(t) for t in toks])); continue
        if 13 <= ind <= 17:
            grupa = label; subt.append(('R',asort,period,gmina,grupa,[num(t) for t in toks])); continue
        if ind >= 18:
            vals = [num(t) for t in toks]
            if len(vals)==5: q,c,n,v,b = vals
            elif len(vals)==4: q,n,v,b = vals; c=None
            else: raise ValueError(f'{path}: {line!r} -> {toks}')
            rows.append(dict(asort=asort, rok=period[0], mies=period[1], gmina=gmina, grupa_s=grupa, grupa=label, ilosc=q, cena=c, netto=n, vat=v, brutto=b))
            continue
        raise ValueError(f'unhandled {ind}: {line!r}')
    return rows, subt, totals
if __name__=='__main__':
    rows, subt, totals = parse(sys.argv[1])
    json.dump(dict(rows=rows, subt=subt, totals=totals), open(sys.argv[2],'w'), ensure_ascii=False)
    print(len(rows), 'detail rows'); print(totals)
