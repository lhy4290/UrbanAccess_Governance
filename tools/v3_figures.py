"""T082. Four v3 figures, drawn only from registered run outputs. v2 figures are not touched.

python -X utf8 tools/v3_figures.py OUTPUT_FOLDER
"""
import csv,hashlib,json,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,Normalize
from matplotlib.lines import Line2D
import shapely
from shapely.plotting import plot_polygon

MODEL={'A0':'#C07D1E','A1':'#2E7FB8','A2':'#A3304C'}
NAME={'A0':'A0 straight line','A1':'A1 network','A2':'A2 network + age speed','B0':'No new sites'}
PAPER,INK,MUTED,GRID,NONE='#F7F6F2','#23343D','#506271','#DAD8D0','#8A8F94'
VERSION={'P':'Village points','R':'Residential buildings'}
RESERVED=['H1','H2','H3','H4','H5','H6','H7']
WHAT={'H1':'H1  65+ 2.7 km/h','H2':'H2  65+ 3.3 km/h','H3':'H3  13 min','H4':'H4  17 min','H5':'H5  2.7 km/h, 13 min','H6':'H6  3.3 km/h, 17 min','H7':'H7  65+ avoid steps'}
FILES={'cov_P':'results/runs/RUN-20261229-002/coverage.csv','cov_R':'results/runs/RUN-20261229-003/coverage.csv','sets_P':'results/runs/RUN-20261229-005/sets.csv','sets_R':'results/runs/RUN-20261229-006/sets.csv',
 'rel_P':'results/runs/RUN-20261229-005/relations.csv','rel_R':'results/runs/RUN-20261229-006/relations.csv','vil_P':'results/runs/RUN-20261229-039/villages.csv','vil_R':'results/runs/RUN-20261229-040/villages.csv',
 'bounds':'docs/T080/bounds.csv','scores':'docs/T080/scores.csv','shapes':'results/runs/RUN-20261227-001/population.csv','points':'results/runs/RUN-20261227-009/demand.csv'}
CLAIMS={'FIG-V3-01':'CL-032;CL-033','FIG-V3-02':'CL-034;CL-035','FIG-V3-03':'CL-036;CL-037','FIG-V3-04':'CL-038'}
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(k):
    with open(FILES[k],encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def verified():
    known={r['path']:r['sha256'] for n in ('datasets','evidence') for r in csv.DictReader(open(f'control/{n}.csv',encoding='utf-8-sig')) if r['status'] in ('qa_passed','verified')}
    for p in FILES.values():assert known.get(p)==sha(p),'not registered or changed: '+p

def style(ax,grid='x'):
    ax.set_facecolor(PAPER);ax.tick_params(length=0,labelsize=9,colors=MUTED)
    for s in ax.spines.values():s.set_visible(False)
    if grid:ax.grid(axis=grid,color=GRID,lw=.8);ax.set_axisbelow(True)

def page(title,sub,foot,size):
    fig=plt.figure(figsize=size,facecolor=PAPER);h=size[1]
    fig.text(.04,1-.38/h,title,fontsize=16,color=INK,va='center',weight='bold');fig.text(.04,1-.72/h,sub,fontsize=10,color=MUTED,va='center')
    fig.text(.04,.16/h,foot,fontsize=7.5,color=MUTED,va='bottom');return fig

def coverage():
    fig=page('Most of the gap follows where demand is placed','65+ potential access to an existing clinic within 15 minutes, model A2',
        'RUN-20261229-002, 003, 039, 040. Pale = lower coverage. Dots on the left map are the village points used in version P. Residential version allocates people by building footprint area; it is also an estimate.\nPopulation 387,629 aged 18+. Sources: Taipei City, NLSC, NHIA, © OpenStreetMap contributors (ODbL).',(12,5.6))
    shapes={x['village']:shapely.from_wkt(x['wkt_3826']) for x in read('shapes')};ramp=LinearSegmentedColormap.from_list('t',['#DCEDE6','#A4D0BE','#58A89D','#276C76','#17454F']);norm=Normalize(0,100)
    for i,v in enumerate('PR'):
        ax=fig.add_axes([.03+.335*i,.19,.325,.6]);ax.set_axis_off();ax.set_aspect('equal')
        share={x['village']:100*float(x['covered'])/float(x['denominator']) for x in read('vil_'+v) if (x['scenario'],x['plan'],x['group'])==('NOM_A2','B0','older')}
        for k,s in shapes.items():plot_polygon(s,ax=ax,add_points=False,facecolor=ramp(norm(share[k])),edgecolor=PAPER,linewidth=.8)
        if v=='P':ax.scatter([float(x['x']) for x in read('points')],[float(x['y']) for x in read('points')],s=7,color=INK,edgecolors=PAPER,linewidths=.5,zorder=3)
        ax.set_title(f'{VERSION[v]} ({v})',loc='left',fontsize=11,color=INK)
    c=fig.add_axes([.04,.175,.2,.02]);b=fig.colorbar(plt.cm.ScalarMappable(norm,ramp),cax=c,orientation='horizontal');b.outline.set_visible(False);c.tick_params(length=0,labelsize=8,colors=MUTED);b.set_ticks([0,50,100],labels=['0%','50%','100% of 65+ covered'])
    ax=fig.add_axes([.79,.27,.18,.48]);style(ax);y=[3.3,2.7,1.3,.7]
    for yy,(m,v) in zip(y,[(m,v) for m in ('A1','A2') for v in 'PR']):
        n=float(next(x['uncovered'] for x in read('cov_'+v) if (x['model'],x['minutes'],x['area'],x['group'])==(m,'15','all','all')))
        ax.barh(yy,n,.5,color=MODEL[m],alpha=1 if v=='P' else .55);ax.text(n+700,yy,f'{n:,.0f}',va='center',fontsize=9.5,color=INK)
    ax.set_yticks(y,['A1, points','A1, buildings','A2, points','A2, buildings']);ax.set_xlim(0,45000);ax.set_xticks([0,20000,40000],['0','20,000','40,000']);ax.set_title('People aged 18+ not covered',loc='left',fontsize=11,color=INK)
    return fig

def optimal():
    fig=page('Different plans can be equally good','Number of three-site plans that reach each model\'s best 15-minute coverage, out of 3,697,960',
        'RUN-20261229-005, 006. Complete enumeration, each optimum confirmed by HiGHS with zero gap. Logarithmic scale. Counts of plans are not probabilities.',(11,5))
    for i,v in enumerate('PR'):
        ax=fig.add_axes([.17+.42*i,.2,.36,.55]);style(ax);rows=[(NAME[r['model']],int(r['optimal_sets']),MODEL[r['model']]) for r in read('sets_'+v) if r['minutes']=='15']
        rows.append(('Optimal in all three',next(int(r['common']) for r in read('rel_'+v) if (r['minutes'],r['model1'])==('15','all')),INK))
        for y,(n,k,c) in enumerate(rows):ax.plot([1,k],[y,y],color=c,lw=2);ax.plot(k,y,'o',ms=10,color=c,mec=PAPER,mew=2);ax.annotate(f'{k:,}',(k,y),xytext=(0,9),textcoords='offset points',ha='center',fontsize=10,color=INK)
        ax.set_xscale('log');ax.set_xlim(.8,2e7);ax.set_ylim(3.5,-.7);ax.set_yticks(range(4),[r[0] for r in rows] if i==0 else ['']*4);ax.set_xticks([1,100,10000,1000000],['1','100','10,000','1,000,000']);ax.minorticks_off();ax.set_title(f'{VERSION[v]} ({v})',loc='left',fontsize=11,color=INK)
    return fig

def regret():
    fig=page('The finer model removes the worst ties, but its chosen plan is not always better','Regret in scenarios reserved until plans were frozen, in percentage points of population',
        'RUN-20261229-025 to 038. Bar = smallest to largest regret among tied optimal plans. Dot = plan picked by the fixed ID rule (T1). A larger set cannot have a smaller maximum,\nso the order of bar ends is not a finding; the size of the change is. Every scenario has slower or restricted older walkers on the same network, which favours A2.',(12,7.4))
    B={(r['version'],r['scenario'],r['set']):r for r in read('bounds')};S={(r['version'],r['scenario'],r['plan']):float(r['regret_pp'] or 0) for r in read('scores')}
    for i,v in enumerate('PR'):
        ax=fig.add_axes([.17+.415*i,.15,.38,.65]);style(ax)
        for y,s in enumerate(RESERVED):
            for j,m in enumerate(MODEL):
                yy=y+(j-1)*.24;r=B[v,s,m];a,b=float(r['min_regret_pp']),float(r['max_regret_pp']);ax.plot([a,b],[yy,yy],color=MODEL[m],lw=4,alpha=.45,solid_capstyle='round');ax.plot(S[v,s,f'T1-{v}-{m}'],yy,'o',ms=8,color=MODEL[m],mec=PAPER,mew=1.5,zorder=3)
        ax.set_ylim(6.6,-.6);ax.set_xlim(-.12,5.4);ax.set_yticks(range(7),[WHAT[s] for s in RESERVED] if i==0 else ['']*7);ax.set_xlabel('Regret (pp)',fontsize=9,color=MUTED);ax.set_title(f'{VERSION[v]} ({v})',loc='left',fontsize=11,color=INK)
        for y in range(6):ax.axhline(y+.5,color=GRID,lw=.8)
    fig.legend(handles=[Line2D([],[],color=c,marker='o',lw=4,ms=8,mec=PAPER,label=NAME[m]) for m,c in MODEL.items()],loc='upper right',bbox_to_anchor=(.97,.895),ncol=3,frameon=False,fontsize=9,labelcolor=INK);return fig

def equity():
    fig=page('With village points, new sites can widen the age gap. With buildings, none did','Coverage of ages 18–64 minus coverage of ages 65+, T1 plans in reserved scenarios',
        'RUN-20261229-025 to 038. Lower means more equal. Each panel shows the plans selected with that demand version. Potential coverage only, not use or health outcomes.',(12,6.6))
    S={(r['version'],r['scenario'],r['plan']):float(r['age_gap_pp']) for r in read('scores')};look={'B0':(NONE,'D'),**{m:(c,'o') for m,c in MODEL.items()}}
    for i,v in enumerate('PR'):
        ax=fig.add_axes([.17+.415*i,.15,.38,.62]);style(ax)
        for y,s in enumerate(RESERVED):
            x={k:S[v,s,k if k=='B0' else f'T1-{v}-{k}'] for k in look};ax.plot([min(x.values()),max(x.values())],[y,y],color=GRID,lw=2,zorder=1)
            for j,(k,(c,m)) in enumerate(look.items()):ax.plot(x[k],y+(j-1.5)*.2,m,ms=8 if m=='o' else 7,color=c,mec=PAPER,mew=1.5,zorder=3)
        ax.set_ylim(6.6,-.6);ax.set_xlim(-.4,18);ax.set_xticks([0,5,10,15]);ax.set_yticks(range(7),[WHAT[s] for s in RESERVED] if i==0 else ['']*7);ax.set_xlabel('Age gap (pp)',fontsize=9,color=MUTED);ax.set_title(f'{VERSION[v]} ({v})',loc='left',fontsize=11,color=INK)
    fig.legend(handles=[Line2D([],[],color=c,marker=m,lw=0,ms=8,mec=PAPER,label=NAME[k]) for k,(c,m) in look.items()],loc='upper right',bbox_to_anchor=(.97,.885),ncol=4,frameon=False,fontsize=9,labelcolor=INK);return fig

def main(out):
    verified();out=Path(out);out.mkdir(parents=True);plt.rcParams.update({'font.family':'DejaVu Sans','svg.hashsalt':'urbanaccess-v3','svg.fonttype':'path'});log=[]
    for name,draw in (('FIG-V3-01',coverage),('FIG-V3-02',optimal),('FIG-V3-03',regret),('FIG-V3-04',equity)):
        fig=draw();fig.savefig(out/(name+'.svg'),metadata={'Date':None});fig.savefig(out/(name+'.png'),dpi=160,metadata={'Software':None});plt.close(fig)
        log.append(dict(figure=name,claims=CLAIMS[name].split(';'),files={x:sha(out/(name+x)) for x in ('.svg','.png')}))
    (out/'figures.json').write_text(json.dumps(dict(note='Generated by tools/v3_figures.py',matplotlib=matplotlib.__version__,inputs={p:sha(p) for p in FILES.values()},figures=log),indent=2),encoding='utf8',newline='\n');print(len(log),'figures')

if __name__=='__main__':main(sys.argv[1])
