from .bind import *
from matplotlib.patches import Rectangle
from math import dist,isfinite

def pct(x):return f'{float(x)*100:.2f}%'
def label(p,x,y,n,title):
    p.text(x,y,n,11,colors[2],True)
    p.text(x+26,y,title,13,ink,True)
def sites(L,ax,show,detail=False):
    if not show:
        points(ax,list(L.candidates.values()),'o','none','#827151',32 if detail else 13,.8,5)
        points(ax,list(L.origins.values()),'o',colors[2],paper,31 if detail else 18,.6,6)
    points(ax,L.clinics,'P',C['clinic'],paper,75 if detail else 42,.75,7)
    if show:
        for i,ids in enumerate(L.sets):
            points(ax,[L.candidates[k] for k in sorted(ids-L.shared)],'s^D'[i],colors[i],paper,118 if detail else 91,1,8)
        for k in L.shared:
            pt=[L.candidates[k]]
            points(ax,pt,'^',colors[1],ink,280,1,9)
            points(ax,pt,'D',colors[2],paper,56,1,10)
def plan_key(p,x,y):
    for j,(name,m,color) in enumerate([('Existing','P',C['clinic']),('A0','s',colors[0]),('A1','^',colors[1]),('A2','D',colors[2]),('A1 + A2','^',colors[1])]):
        u=x+[0,95,151,207,266][j]
        p.symbol(u,y,m,color,color,10 if j==4 else 7)
        if j==4:p.symbol(u,y,'D',colors[2],paper,5)
        p.text(u+12,y,name,10.6)
def atlas(L,wide,core):
    if core:
        p=Page(4,'Different sites, but is the loss inevitable?',
          'Freeze the first solution from each model. Score all three using the same 15-minute, age-based walking scenario.',
          wide,'E2–E3   /   RUN 017–019, 024, 026–032   •   CL-019–022, 024–027   •   TWD97 / TM2 zone 121   ·   EPSG:3826   •   Pilot clinics shown. Outside records are incomplete.')
    else:
        p=Page(1,'Where clinics meet the walking network',
          'Taipei pilot   /   Da’an and Wanhua   •   89 village origins represent 387,629 registered adults. Each candidate is a hypothetical service location.',
          wide,'E0   /   RUN 001, 005, 008, 009   •   CL-008, 013–014   •   TWD97 / TM2 zone 121   ·   EPSG:3826   •   OSM 26 Dec 2026   •   Waterways and simple water polygons only.')
    H=p.H
    top=161 if core else 115
    split=(420 if wide else 534) if core else (427 if wide else 535)
    if core:
        for i,(v,txt) in enumerate([('8','distinct sites across three first plans'),('4,562','fewer reached by A1 vs A2 at reference'),(f'{L.means[2]:.3f} pp','A2 mean regret across six tests')]):
            u=32+i*388
            p.rule(u,109,354)
            p.text(u,131,v,21,colors[2],True)
            p.text(u+[27,86,119][i],132,txt,11.4)
        windows=[L.candidates[min(ids,key=int)] for ids in [L.shared,L.sets[0],L.sets[2]-L.shared]]
        titles=['Shared by A1 and A2','A0 only','A2 only']
    else:
        windows=[min(L.origins.values(),key=lambda pt:dist(pt,(p0.centroid.x,p0.centroid.y))) for p0 in L.districts]
        titles=['Wanhua   /   central origin','Da’an   /   central origin']
    width=710 if not wide else 698
    ax=p.map(L,32,top,width,split-top-10,labels=True)
    sites(L,ax,core)
    w=367 if core else 557
    h=H-split-108
    for i,pt in enumerate(windows):
        x=32+i*(384 if core else 579)
        p.rule(x,split,w)
        label(p,x,split+16,chr(65+i),titles[i])
        a,b,c,d=window(*pt,1250,1250*h/w)
        ax.add_patch(Rectangle((a,c),b-a,d-c,lw=1.25,ls='--',ec=ink,fc='none',zorder=12))
        ax.text(a,d,chr(65+i),va='bottom',ha='left',color=paper,fontsize=9,fontweight='bold',bbox=dict(fc=ink,pad=1,ec='none'),zorder=15)
        zoom=p.map(L,x,split+30,w,h,(a,b,c,d))
        sites(L,zoom,core,True)
    x=755
    if core:
        plan_key(p,x+6,top+3)
        y=top+30
        for i,(s,off) in enumerate(zip(['PLAN','COVERED','AGE 65+','REGRET'],[0,159,270,405])):
            p.text(x+off,y,s,10,muted,True,'right' if i else 'left')
        step=26 if wide else 34
        for i,r in enumerate(L.score):
            yy=y+step*(i+1)
            p.rule(x,yy-step*.51,405)
            p.text(x,yy,r['model'],13,colors[i],True)
            for off,s in zip([159,270,405],[f"{int(r['covered']):,}",pct(r['older']),f"{float(r['regret_pp']):.3f} pp"]):
                p.text(x+off,yy,s,12.5,ink,True,'right')
        y+=step*3+24
        for j,s in enumerate(['Same 282 candidates, three sites, B3 maximum coverage.',
                         'Regret = optimal minus fixed coverage in percentage points.',
                         'A2 leads by design in its own reference scenario.',
                         'Eight triples are optimal under all models. A shared',
                         'choice could remove the observed reference loss.',
                         'A2 reached more than A1 in five tests, tying once.']):
            p.text(x,y+j*(17 if wide else 23)+(6 if j>=3 else 0),s,11.4,ink if j>=3 else muted,j==5)
        if not wide:
            p.text(x,y+160,'Walking speeds   /   ages 18–64 and 65+ in km/h',11,ink,True)
            p.text(x,y+180,'A0   straight 4.8 / 4.8      A1   streets 4.8 / 4.8      A2   streets 4.8 / 3.0',10,muted)
        note='Detail selection   /   Lowest site ID in each group.     •     All-adult N = 387,629, age 65+ n = 116,147.     •     Fixed plans, zero solver gaps. Potential reach only.'
    else:
        label(p,x,top+9,'01','Study inventory')
        for j,(key,m,fc,ec) in enumerate([('93 located pilot clinics out of 95 records','P',C['clinic'],C['clinic']),('282 candidate sites, each costing one unit','o','none','#827151'),('89 demand origins, one per village','o',colors[2],colors[2])]):
            y=top+41+j*(25 if wide else 32)
            p.symbol(x+6,y,m,fc,ec)
            p.text(x+26,y,key,12)
        y+=33
        p.rule(x,y-14,410)
        label(p,x,y+4,'02','Network and land')
        for i,(s,k) in enumerate([('Primary roads','primary'),('Secondary and tertiary roads','secondary'),('Other walking links','walk'),('Water features','water'),('District boundary','edge')]):
            u=x+(i%2)*195; yy=y+32+(i//2)*(23 if wide else 30)
            p.rule(u,yy,22,C[k],3 if i<4 else 1.5)
            p.text(u+29,yy,s,10.9)
        for j,s in enumerate(['Roads show the walkable graph. Outside clinics contribute','to the model where available but are omitted from this map.','A location alone cannot establish capacity or use.']):
            p.text(x,yy+30+j*(17 if wide else 21),s,11.6,muted)
        note='Detail selection   /   Nearest village origin to each district centroid.     •     Insets use the same symbols.     •     Locations may coincide at overview scale.'
    p.text(32,H-64,note,10.8,muted)
    return p


def access(L,wide):
    p=Page(2,'Which older residents can reach a clinic in 15 minutes?',
      'Same 116,147 residents aged 65+ and existing services throughout. Each village takes the time from its representative origin to the nearest clinic.',
      wide,'E1   /   RUN 015   •   CL-017–018   •   TWD97 / TM2 zone 121   ·   EPSG:3826   •   Walking speeds are assumptions. A2 is uncalibrated. Outside clinic data are incomplete.')
    h=180 if wide else 213
    y=136 if wide else 154
    Y=410 if wide else 498
    for j,(m,speed) in enumerate(zip(models,['Straight line   /   4.8 km/h','Walking network   /   4.8 km/h','Age-based network   /   3.0 km/h'])):
        x=32+384*j
        label(p,x,y-20,m,speed)
        fill={k:C['ramp'][np.searchsorted([5,10,15,20],t)] if isfinite(t) else None for k,t in L.times[j].items()}
        p.map(L,x,y,367,h,fill=fill,labels=True)
        r=L.cov[m,'older']
        p.text(x+(367-h*9300/5400)/2 if wide else x,y+h+17,pct(r['ratio']),17,ink,True)
        p.text(x+(367-h*9300/5400)/2+103 if wide else x+103,y+h+17,f"{int(r['covered']):,} within 15 min",12)
    p.text(32,y+h+43,'Minutes',11,ink,True)
    for i,s in enumerate(['≤ 5','> 5 to 10','> 10 to 15','> 15 to 20','> 20','No route']):
        x=115+i*137
        p.rect(x,y+h+36,24,14,(C['ramp']+[paper])[i],ink if i==5 else 'none','////' if i==5 else None)
        p.text(x+31,y+h+43,s,11)
    p.rule(32,Y-39,1136)
    for j,desc in enumerate(['Street detour    /    A1 − A0','Slower walking    /    A2 − A1']):
        x=32+j*384
        label(p,x,Y-20,chr(68+j),desc)
        fill={}
        for k,v in L.times[j].items():
            change=L.times[j+1][k]-v
            ix=0 if change< -5 else 1 if change<0 else 2 if change==0 else 3 if change<=5 else 4
            fill[k]=C['diverging'][ix] if isfinite(change) else None
        p.map(L,x,Y,367,h,fill=fill,labels=True)
    x=800
    p.text(x,Y-20,'Change in walking time  /  minutes',13,ink,True)
    for i,s in enumerate(['< −5','−5 to < 0','0','> 0 to 5','> 5']):
        p.rect(x+i*72,Y+3,71,16,C['diverging'][i])
        p.text(x+35+i*72,Y+30,s,10.5,ink,False,'center')
    p.text(x,Y+52,'Hatching marks an undefined change (no route).',11,muted)
    p.text(x,Y+86,'10,016 fewer older adults',18,colors[2],True)
    for i,s in enumerate(['fall within 15 minutes when speed alone changes','from 4.8 to 3.0 km/h on the same network.','Residents with no route remain in the denominator.','Map area does not measure population.']):
        p.text(x,Y+112+i*19,s,11.6,ink)
    return p

def stats(L,wide):
    p=Page(3,'What changes after sites are fixed?',
      'Existing coverage, site overlap and performance under stress answer different questions. Read each panel against its own benchmark.',
      wide,'E1–E3   /   RUN 015, 017–019, 024, 026–032   •   CL-017–027   •   387,629 adults  /  271,482 aged 18–64  /  116,147 aged 65+   •   No scenario probabilities assumed.')
    H=p.H
    span=(H-193)/2
    for i,(head,unit) in enumerate([
        ('Existing coverage','All adults within 15 min   /   %'),
        ('Existing coverage by age','18–64 vs 65+ within 15 min   /   %'),
        ('Do the first plans overlap?','Jaccard   /   shared sites ÷ distinct sites'),
        ('Loss under the A2 reference','Regret   /   percentage points'),
        ('Loss across six tests','Regret vs each scenario optimum   /   pp'),
        ('Age gap at 10 minutes','Fixed plans   /   coverage by age and gap')]):
        x=32+384*(i%3);y=116+span*(i//3);w=363
        p.rule(x,y,w,muted)
        label(p,x,y+18,'ABCDEF'[i],head)
        p.text(x,y+40,unit,11.7,muted)
        def at(f):return y+56+f*(span-91)
        if i in (0,3):
            for j,m in enumerate(models):
                value=float(L.cov[m,'all']['ratio'])*100 if not i else float(L.score[j]['regret_pp'])
                yy=at(.14+j*.32)
                p.text(x,yy,m,13,ink,True)
                p.rect(x+35,yy-7,236,14,'#e4e5df')
                p.rect(x+35,yy-7,236*value/(100 if not i else 4),14,colors[j])
                p.text(x+w,yy,f'{value:.2f}%' if not i else f'{value:.3f}',13,ink,True,'right')
            p.text(x,at(1.02),'0 to 100%   /   baseline clinics only' if not i else '0 to 4 pp   /   lower is better',11,muted)
        if i in (1,5):
            for pos,s in zip([0,140,235,362],['Model','18–64','65+','Gap (pp)']):
                p.text(x+pos,at(.04),s,11,muted,True,'right' if pos else 'left')
            for j,m in enumerate(models):
                r=L.stress['THRESHOLD_10'][j]
                a,b=[float(L.cov[m,k]['ratio'] if i==1 else r[k]) for k in ('adult','older')]
                yy=at(.29+.3*j)
                p.text(x,yy,m,12,colors[j],True)
                for pos,val in zip([140,235,362],[pct(a),pct(b),f'{100*(a-b):.2f}']):
                    p.text(x+pos,yy,val,12,ink,True,'right')
                p.rule(x,yy+11,w)
        if i==2:
            for j,(a,b,v) in enumerate(L.jaccard):
                yy=at(.14+j*.32)
                p.text(x,yy,f'A{a}  /  A{b}',12,ink,True)
                shared=len(L.sets[a]&L.sets[b]);den=6-shared
                for k in range(den):p.symbol(x+96+k*26,yy,'o',colors[2] if k<shared else paper,colors[2] if k<shared else muted,11)
                p.text(x+w,yy,f'{shared}/{den}   =   {v:.2f}',12,ink,True,'right')
            p.text(x,at(1.02),'Filled circle = site in both first plans',11,muted)
        if i==4:
            for j,m in enumerate(models):p.text(x+186+j*70,at(0),m,11,ink,True,'center')
            for k,(name,rs) in enumerate(zip(['65+ at 2.4 km/h','65+ at 3.6 km/h','10 minutes','20 minutes','Pilot clinics only','Residential weights','Mean'],list(L.stress.values())+[None])):
                yy=at(.145+k*.145)
                p.text(x,yy,name,10.8,ink,rs is None)
                for j in range(3):
                    v=float(rs[j]['regret_pp']) if rs else L.means[j]
                    if rs:p.rect(x+153+70*j,yy-(span-91)*.068,67,(span-91)*.136,C['ramp'][min(4,int(v))])
                    p.text(x+186+70*j,yy,f'{v:.3f}',10.4,'white' if rs and v>=3 else ink,rs is None,'center')
        p.text(x,y+span-13,['A0 straight  /  A1 streets  /  A2 age-based streets','Gap = younger minus older coverage.','Three sites per plan. Tied choices may differ.','A2 has an advantage by construction.','Bands from 0, 1, 2, 3, 4 pp  /  unweighted mean','Maximizing total reach leaves a gap.'][i],10.9,muted)
    p.text(32,H-65,'Regret = best achievable coverage minus fixed coverage.   •   A1 and A2 tie under residential weighting.   •   The 10-minute comparison uses the same three frozen plans.',10.7,ink)
    return p
def build(n,L,wide):
    return atlas(L,wide,n==4) if n in (1,4) else access(L,wide) if n==2 else stats(L,wide)
