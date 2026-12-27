"""Common projected layers, scales, typography and responsive A3 canvas."""
import csv,json,os
from pathlib import Path
import numpy as np
import shapely as sh
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from shapely.plotting import patch_from_polygon
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from .water import read,sha
os.environ['SOURCE_DATE_EPOCH']='1798416000'
mpl.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'svg.hashsalt':'UA-GIS-v1','path.simplify':False,'hatch.linewidth':.45})
C=json.loads(Path('visualization/style.json').read_text(encoding='utf8'))
ink=C['ink']; muted=C['muted']; paper=C['paper']; colors=C['models']
models=['A0','A1','A2']
DS={r['dataset_id']:r for r in read('datasets')}
def rows(n):
    key=f'DS-20261227-{n:03}' if n else 'DS-20261228-001'
    r=DS[key]
    assert r['status']=='qa_passed' and sha(r['path'])==r['sha256'],key
    with open(r['path'],encoding='utf8') as f:return list(csv.DictReader(f))
def xy(r):return float(r['x']),float(r['y'])
class Layers:
    def __init__(self):
        self.v={r['village']:sh.from_wkt(r['wkt_3826']) for r in rows(6)}
        self.districts=[sh.union_all([p for k,p in self.v.items() if k.startswith(prefix)]) for prefix in ('63000070','63000030')]
        self.clinics=[xy(r) for r in rows(20) if r['scope']=='pilot' and r['status']=='included']
        self.candidates={r['id']:xy(r) for r in rows(22)}
        self.origins={r['village']:xy(r) for r in rows(19)}
        assert [len(x) for x in (self.v,self.clinics,self.candidates,self.origins)]==[89,93,282,89]
        self.water=[(r['kind'],sh.from_wkt(r['wkt'])) for r in rows(0)]
        pts={r['node']:(float(r['x3826']),float(r['y3826'])) for r in rows(11)}
        roads=[[],[],[]]
        for r in rows(12):
            a,b=pts[r['u']],pts[r['v']]
            if not (298000<a[0]<308000 and 2766000<a[1]<2772200):continue
            k=r['highway'].split('_')[0]
            roads[2 if k=='primary' else 1 if k in ('secondary','tertiary') else 0].append([a,b])
        self.roads=[]
        for segments in roads:
            lines=sh.linestrings(segments)
            self.roads.append((lines,sh.STRtree(lines)))
def points(ax,pts,m,fc,ec,size=20,lw=.8,z=7):
    a,b=ax.get_xlim();c,d=ax.get_ylim()
    pad=(b-a)*(.5*size**.5+lw)/(ax.get_position().width*ax.figure.get_figwidth()*72)
    pts=[(x,y) for x,y in pts if a+pad<x<b-pad and c+pad<y<d-pad]
    if len(pts):ax.scatter(*zip(*pts),marker=m,s=size,facecolor=fc,edgecolor=ec,linewidth=lw,zorder=z)
def window(x,y,w,h):return x-w/2,x+w/2,y-h/2,y+h/2
class Page:
    def __init__(self,n,title,subtitle,wide,ref):
        self.n=n;self.wide=wide
        self.H=675 if wide else 1200*297/420
        self.f=plt.figure(figsize=(16,9) if wide else (420/25.4,297/25.4),facecolor=paper)
        self.unit=self.f.get_figwidth()*72/1200
        self.text(32,22,'URBANACCESS     /     TAIPEI     +     HEALTHCARE ACCESS',11,ink,True)
        self.text(1168,22,f'FIG–{n:02}     /     04     •     DA’AN  +  WANHUA',11,colors[2],True,'right')
        self.rule(32,38,1136,ink,1.2)
        self.text(32,64,title,28,ink,True)
        self.text(33,92,subtitle,13,muted)
        self.rule(32,self.H-51,1136,ink)
        self.text(32,self.H-35,ref,10,ink,True)
        self.text(32,self.H-16,'Taipei City Government  /  NLSC  /  NHI  /  © OpenStreetMap contributors (ODbL)     •     June 2025 register, 2026 geography     •     Analysis 27 Dec 2026     •     UA-GIS 1.0',9.7,muted)
    def text(self,x,y,s,size=12,c=ink,b=False,align='left'):
        return self.f.text(x/1200,1-y/self.H,s,fontsize=size*self.unit,color=c,fontweight='bold' if b else 'normal',ha=align,va='center')
    def rule(self,x,y,w,c='#bdc5c4',lw=.7):
        self.f.add_artist(Line2D([x/1200,(x+w)/1200],[1-y/self.H]*2,color=c,lw=lw))
    def rect(self,x,y,w,h,c,edge='none',hatch=None):
        self.f.add_artist(Rectangle((x/1200,1-(y+h)/self.H),w/1200,h/self.H,fc=c,ec=edge,hatch=hatch,lw=.5))
    def symbol(self,x,y,m,fc,ec,size=8):
        self.f.add_artist(Line2D([x/1200],[1-y/self.H],marker=m,ms=size,mfc=fc,mec=ec,mew=1.2,ls='none'))
    def map(self,L,x,y,w,h,limits=None,fill=None,labels=False):
        a,b,c,d=limits or C['extent']
        k=min(w/(b-a),h/(d-c))
        ww,hh=(b-a)*k,(d-c)*k
        ax=self.f.add_axes([(x+(w-ww)/2)/1200,1-(y+(h+hh)/2)/self.H,ww/1200,hh/self.H])
        ax.set(xlim=(a,b),ylim=(c,d),aspect='equal')
        ax.set_xticks([]);ax.set_yticks([]);ax.set_facecolor('#eeeeea')
        for spine in ax.spines.values():spine.set_color('#c6cecb');spine.set_linewidth(.5)
        box=sh.box(a,c,b,d)
        for code,p in L.v.items():
            if not p.intersects(box):continue
            color=fill[code] if fill else '#fffefa'
            ax.add_patch(patch_from_polygon(p.simplify(2),fc=color or '#faf9f4',ec=ink if not color else '#bdc6c4' if not fill else paper,lw=.35,hatch='////' if not color else None))
        if not fill:
            for i,(ls,tree) in enumerate(L.roads):
                subset=ls[tree.query(box)]
                segs=sh.get_parts(sh.line_merge(sh.multilinestrings(subset))) if len(subset) else []
                ax.add_collection(LineCollection([p.coords[:] for p in segs],colors=[C['walk'],C['secondary'],C['primary']][i],linewidths=[.28,.62,.88][i],zorder=2),autolim=False)
        for kind,p in L.water:
            if not p.intersects(box):continue
            if kind=='surface':ax.add_patch(patch_from_polygon(p,fc=C['water'],ec='none',zorder=1.5))
            else:ax.plot(*p.xy,color=C['water'],lw=2.5 if kind=='river' else .85,zorder=1.6)
        for p in L.districts:ax.add_patch(patch_from_polygon(p.simplify(1),fc='none',ec=C['edge'],lw=.95,zorder=4))
        if labels:
            for u,v,name in [(300000,2771440,'WANHUA'),(305500,2771440,'DA’AN')]:
                ax.text(u,v,name,ha='center',va='center',fontsize=9*self.unit,fontweight='bold',color=ink,zorder=9,bbox=dict(fc=paper,ec='none',pad=1))
        length=1000 if not limits else 250
        X=a+11/k;Y=c+12/k
        ax.add_patch(Rectangle((X-6/k,Y-8/k),length+12/k,27/k,fc=paper,ec="none",zorder=12))
        ax.plot([X,X+length],[Y,Y],lw=2,color=ink,marker='|',ms=6,zorder=13)
        ax.text(X+length/2,Y+5/k,'1 km' if length==1000 else '250 m',ha='center',fontsize=9*self.unit,color=ink,zorder=13,bbox=dict(fc=paper,ec='none',pad=.5))
        ax.text(b-13/k,d-8/k,'N',va='top',ha='center',fontsize=9*self.unit,color=ink,fontweight='bold',zorder=14)
        ax.annotate('',(b-13/k,d-17/k),(b-13/k,d-36/k),arrowprops=dict(arrowstyle='-|>',color=ink,lw=1.1),zorder=13)
        return ax
    def save(self,folder):
        path=folder/f'FIG-{self.n:02}'
        if self.wide:self.f.savefig(str(path)+'-preview.png',dpi=120)
        else:
            for kind in ['pdf','svg','png']:
                if kind=='png':self.f.set_size_inches(4961.01/300,3508.01/300)
                self.f.savefig(path.with_suffix('.'+kind),dpi=C['dpi'])
        plt.close(self.f)
