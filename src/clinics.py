import csv,sys,re,unicodedata,json,shapefile,collections
from pathlib import Path
from shapely.geometry import shape,Point
from shapely.ops import unary_union
from shapely.prepared import prep
d,z,city,nhi=sys.argv[1:]
def table(p,enc):
    return [x for x in csv.reader(open(p,encoding=enc,newline='')) if x]
def norm(s):
    return re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('台','臺').replace('–','-').replace('之','-'))
def address(s):
    s=norm(s)
    def digits(m):
        a=m[1].translate(str.maketrans('〇零一二三四五六七八九','00123456789'))
        if '十' in a:
            b,c=a.split('十',1)
            a=(b or '1')+(c or '0')
        return a
    s=re.sub(r'([〇零一二三四五六七八九十]+)(?=段|巷|弄|號|樓|F)',digits,s)
    return re.sub(r'(?<=號)\(?1(?:樓|F)\)?$','',s)
c=table(city,'cp950')
n=table(nhi,'utf-8-sig')
index=collections.defaultdict(list)
for j,x in enumerate(c[1:],1):index[norm(x[2]),address(x[4])].append((j,x))
parts=collections.defaultdict(list)
for rec in shapefile.Reader(z+'/VILLAGE_NLSC_1151126.shp').iterShapeRecords():
    if rec.record[1]=='臺北市':parts[rec.record[2]].append(shape(rec.shape.__geo_interface__))
areas={k:prep(unary_union(v)) for k,v in parts.items()}
seen=collections.Counter(x[0] for x in n[1:])
out=[]
used=set()
for x in n[1:]:
    addr=address(x[4])
    if not addr.startswith(('臺北市','新北市')):continue
    district=next((k for k in areas if addr.startswith('臺北市'+k)),'')
    scope='pilot' if district in ['大安區','萬華區'] else ('other_taipei' if district else 'outside_or_unknown')
    tags=set(x[8].split(','))
    name=norm(x[1])
    coords=['','']
    if x[6]!='4' or x[2] not in ('一般診所（醫務室）','西醫診所','專科診所'):reason='type'
    elif x[9] and x[9]<='20261227':reason='ended'
    elif x[13]>'20261227':reason='future'
    elif not tags.intersection(['不分科','家醫科','家庭醫學科','一般科']):reason='other_specialty' if x[8] else 'missing_specialty'
    elif seen[x[0]]!=1:reason='duplicate_id'
    elif not district:reason='outside_or_unknown'
    else:
        cand=index.get((name,addr),[])
        if len(cand)!=1:reason='ambiguous' if cand else 'unmatched'
        else:
            j,y=cand[0]
            used.add(j)
            try:
                coords=list(map(float,y[5:7]))
                reason='pass' if areas[district].covers(Point(*coords)) else 'wrong_district'
            except ValueError:reason='bad_coord'
    out.append([x[0],scope,district,reason,*coords])
with (Path(d)/'clinic_audit.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.writer(f)
    w.writerow(['id','scope','district','status','lon','lat'])
    w.writerows(out)
qa=dict(fields=[c[0],n[0]],source_rows=[len(c)-1,len(n)-1],city_unused_by_eligible=sorted(set(range(1,len(c)))-used),city_without_nhi_key=[],counts={k:collections.Counter(x[3] for x in out if x[1]==k) for k in ['pilot','other_taipei','outside_or_unknown']})
keys={(norm(x[1]),address(x[4])) for x in n[1:]}
qa['city_without_nhi_key']=sorted(j for k,v in index.items() if k not in keys for j,y in v)
(Path(d)/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf8')
print(qa['counts'])
