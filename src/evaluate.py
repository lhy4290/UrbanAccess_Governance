"""E2 reference evaluation. No re-selection. Exact multiplicities via grouped coverage masks."""
import csv,json,sys,math,hashlib,itertools,collections
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.optimize import linear_sum_assignment
from freeze import inputs
from travel import read

def enumerate_ties(w,matrices,k=3):
    # A signature contains every newly covered origin-group for each model.
    groups=collections.Counter(zip(*[
        [int.from_bytes(np.packbits(row,bitorder='little').tobytes(),'little') for row in a.T]
        for a in matrices]))
    scores={0:0}
    def value(bits):
        if bits not in scores:
            scores[bits]=sum(int(x) for i,x in enumerate(w) if bits>>i&1)
        return scores[bits]
    histogram=collections.Counter()
    for triple in itertools.combinations_with_replacement(groups,k):
        multiplicity=math.prod(math.comb(groups[x],n) for x,n in collections.Counter(triple).items())
        if not multiplicity:continue
        gains=tuple(value(a|b|c) for a,b,c in zip(*triple))
        histogram[gains]+=multiplicity
    assert sum(histogram.values())==math.comb(len(matrices[0].T),k)
    return histogram

def geography(x,y):
    dist=cdist(x,y)
    u,v=linear_sum_assignment(dist)
    return [float(dist[u,v].mean()),float(dist[u,v].max()),float(dist.min(axis=0).mean()),float(dist.min(axis=1).mean())]

def main(folder,model,demand,candidates,a0,a1,a2,pop,*files):
    d=Path(folder)
    plans=[json.loads(Path(p).read_text()) for p in files]
    assert model=='A2' and len(plans)==6
    oracle=plans[2]
    assert oracle['model']=='A2' and oracle['status']=='optimal' and oracle['gap']==0
    def save(name,header,rows):
        with (d/name).open('w',newline='',encoding='utf8') as f:
            writer=csv.writer(f)
            writer.writerow(header.split())
            writer.writerows(rows)
    masks=[]
    for i,file in enumerate([a0,a1,a2]):
        w,b,a,ids,origins,sites=inputs(demand,candidates,file)
        assert int(w[b<=15].sum())==plans[i]['existing']
        masks.append((b[:,None]>15)&(a<=15))
    hist=enumerate_ties(w,masks)
    save('all_triples.csv','gain_A0 gain_A1 gain_A2 multiplicity',[(*g,n) for g,n in sorted(hist.items())])
    top=[max(g[i] for g in hist) for i in range(3)]
    assert all(top[i]==plans[i]['covered']-plans[i]['existing'] for i in range(3))
    ties=[]
    for i in range(3):
        gains=collections.Counter()
        for g,n in hist.items():
            if g[i]==top[i]:gains[g[2]]+=n
        ties.append(['A'+str(i),sum(gains.values()),min(gains),max(gains),gains[top[2]]])
    save('ties.csv','model optimal_triples min_ref_gain max_ref_gain also_ref_optimal',ties)
    idx=np.arange(len(w))
    districts=np.repeat([x['village'][:8] for x in origins],2)
    coords={s['id']:[float(s['x']),float(s['y'])] for s in sites}
    scores=[]
    detail=[]
    for p in [dict(id='B0',model='B0',role='baseline',sites=[])]+plans:
        columns=[ids.index(s) for s in p['sites']]
        minutes=np.minimum(b,a[:,columns].min(axis=1)) if columns else b
        cover=minutes<=15
        total=int(w[cover].sum())
        assert total<=oracle['covered']
        ratios={}
        for district in ['all','63000030','63000070']:
            for name,who in [('all',idx>=0),('adult',idx%2==0),('older',idx%2==1)]:
                mask=who & ((districts==district) if district!='all' else True)
                den=int(w[mask].sum())
                num=int(w[cover&mask].sum())
                ratios[district,name]=num/den
                detail.append([p['id'],district,name,num,den,num/den,den-num,int(w[mask & ~np.isfinite(minutes)].sum())])
        loss=int(oracle['covered'])-total
        scores.append([p['id'],p['model'],p['role'],total,total-oracle['existing'],ratios['all','all'],ratios['all','adult'],ratios['all','older'],100*(ratios['all','adult']-ratios['all','older']),min(ratios[k,'older'] for k in set(districts)),loss,loss*100/int(w.sum())])
    # B0 has no new sites. It is a gain baseline, not a comparable K=3 plan.
    scores[0][-2:]=[None,None]
    save('scores.csv','plan model role covered gain ratio adult older age_gap_pp worst_district_older regret_people regret_pp',scores)
    save('groups.csv','plan district group covered denominator ratio uncovered unreachable',detail)
    geo=[]
    for p,q in itertools.combinations(plans,2):
        x,y=set(p['sites']),set(q['sites'])
        geo.append([p['id'],q['id'],len(x&y),len(x&y)/len(x|y),*geography([coords[s] for s in sorted(x)],[coords[s] for s in sorted(y)])])
    save('distance.csv','plan1 plan2 shared jaccard matched_mean_m matched_max_m nearest_2_to_1_m nearest_1_to_2_m',geo)
    bundle=dict(id='SET-'+d.name[4:],status='optimal',gap=0,oracle=oracle['id'],reference='REF_A2',plans=[dict(id=p['id'],sites=p['sites'],role=p['role'],sha256=hashlib.sha256(Path(f).read_bytes()).hexdigest()) for p,f in zip(plans,files)])
    (d/'plan.json').write_text(json.dumps(bundle,indent=2))
    from e2_plot import plot
    plot(d,read(pop),plans[:3],coords,scores,ties)
    qa=dict(oracle_run=Path(files[2]).parent.name,triples=sum(hist.values()),ties=ties,scores=scores,main_geography=[geo[i] for i in (0,1,5)])
    (d/'qa.json').write_text(json.dumps(qa,indent=2))
    print(qa)
if __name__=='__main__':main(*sys.argv[1:])
