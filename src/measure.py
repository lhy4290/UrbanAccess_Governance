"""Existing-site potential coverage. Population weighted; no candidate counted."""
import sys,csv,json,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import shapely
from shapely.plotting import plot_polygon
from travel import read

def summarize(items,t):
    den=sum(w for m,w in items)
    num=sum(w for m,w in items if m<=t)
    obs=sorted((m,w) for m,w in items if math.isfinite(m))
    base=sum(w for m,w in obs)
    def quantile(q):
        total=0
        for m,w in obs:
            total+=w
            if total>=q*base:return m
    return [num,den,num/den,den-num,den-base,quantile(.5),quantile(.9)]

def main(folder,models,dem,pop,*files):
    d=Path(folder)
    groups=['adult','older']
    people={x['village']:x for x in read(dem)}
    geom={x['village']:shapely.from_wkt(x['wkt_3826']) for x in read(pop)}
    metrics=[]
    local=[]
    nearest={}
    for model,file in zip(models.split(';'),files,strict=True):
        times={(v,g):[] for v in people for g in groups}
        for x in read(file):
            if x['kind']=='existing':
                for g in groups:times[x['village'],g].append(float(x[g+'_min']))
        for (v,g),values in times.items():
            assert len(values)==261
            m=min(values)
            nearest[model,v,g]=m
            local.append([model,v,g,people[v][g],m,int(m<=15),sum(x<=15 for x in values)])
        for area in ('all','63000030','63000070'):
            for group in ('all',*groups):
                items=[(min(a),int(people[v][g])) for (v,g),a in times.items() if (area=='all' or v.startswith(area)) and group in ('all',g)]
                for t in (5,10,15,20,30):
                    metrics.append([model,area,group,t,*summarize(items,t)])
    def save(file,header,rows):
        with (d/file).open('w',newline='') as f:
            w=csv.writer(f)
            w.writerow(header.split())
            w.writerows(rows)
    save('coverage.csv','model area group threshold_min covered denominator ratio uncovered unreachable median_reachable_min p90_reachable_min',metrics)
    save('villages.csv','model village group weight nearest_min covered15 count15',local)
    primary=[x for x in metrics if x[1]=='all' and x[3]==15]
    assert all(x[4]+x[7]==x[5] for x in metrics)
    assert all(nearest['A0',v,g]<=nearest['A1',v,g]+1e-9 and nearest['A1',v,g]<=nearest['A2',v,g] for v in people for g in groups)
    fig,axes=plt.subplots(2,2,figsize=(11,8))
    colors=['#dce4ea','#d85c35','#16766d','#5e536e']
    for i,(a,b) in enumerate([('A0','A1'),('A1','A2')]):
        for j,area in enumerate(['63000070','63000030']):
            ax=axes[i,j]
            for v,poly in geom.items():
                if not v.startswith(area):continue
                x,y=nearest[a,v,'older'],nearest[b,v,'older']
                k=3 if not math.isfinite(y) else 2 if y<=15 else 1 if x<=15 else 0
                plot_polygon(poly,ax=ax,add_points=False,facecolor=colors[k],edgecolor='white',linewidth=.6)
            ax.set_aspect('equal')
            ax.set_axis_off()
            ax.set_title(['Wanhua','Da’an'][j]+'   |   '+a+' → '+b,loc='left',fontsize=12)
    fig.suptitle('Taipei pilot    /    65+ potential access within 15 minutes',x=.05,ha='left',fontsize=18)
    fig.legend(handles=[Patch(color=c,label=l) for c,l in zip(colors,['Neither','First model only','Both','Network unreachable'])],loc='lower center',bbox_to_anchor=(.5,.075),ncol=4,frameon=False)
    fig.text(.05,.028,'Village representative points · Panels scaled separately · Mixed snapshots · E1 / '+d.name+'\nTaipei Civil Affairs & Health, NLSC, NHIA, © OpenStreetMap contributors (ODbL) · Scenario estimates',fontsize=9)
    fig.tight_layout(rect=(.03,.13,.97,.95))
    fig.savefig(d/'difference.png',dpi=150)
    (d/'qa.json').write_text(json.dumps(dict(primary=primary,thresholds=[5,10,15,20,30],rows=len(metrics),sites='existing only'),indent=2))
    print(primary)
if __name__=='__main__':main(*sys.argv[1:])
