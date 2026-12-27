from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import csv
def rows(n,f):
    return list(csv.DictReader(open(f'results/runs/RUN-20261227-{n:03}/{f}.csv',encoding='utf8')))
P=Path('portfolio')
P.mkdir(exist_ok=True)
c=Canvas(str(P/'Brief.pdf'),pagesize=A4,invariant=1)
c.setTitle('UrbanAccess | When walking assumptions change site choices')
c.setAuthor('UrbanAccess | Supervisor-assisted research brief')
ink='#162E42'
teal='#006D65'
def label(x,y,s,size=11,color=ink,font='Helvetica'):
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawString(x,y,s)
def page(n,title,sub):
    global y
    label(46,793,'URBANACCESS     /     TAIPEI     +     HEALTHCARE ACCESS',10,teal,'Helvetica-Bold')
    label(473,793,'D01    /    0'+str(n)+'   of   02',9)
    label(46,741,title,26,ink,'Helvetica-Bold')
    label(46,716,sub,13,teal)
    label(46,31,'IRIS LIU    /    RESEARCH PORTFOLIO                                      27 DEC 2026    /    PILOT v2.0',9,teal)
    y=678
def para(s,size=11):
    global y
    for line in simpleSplit(s,'Helvetica',size,500):
        label(46,y,line,size)
        y-=size+4
    y-=10
def section(s):
    global y
    label(46,y,s,13,teal,'Helvetica-Bold')
    y-=21
def end():
    print('remaining baseline',y)
    assert y>26
    c.showPage()
page(1,'Would a different walk change the plan?','Three hypothetical service points in Da’an and Wanhua')
para('A planner using a uniform walking speed selected sites that reached 4,562 fewer older residents under an age-specific reference than the plan optimized for that reference. Yet eight site combinations were optimal under all three models. How much of the difference depends on which tied solution the solver returns? [CL-020/021]')
section('01    How many people are within walking range?')
para('The pilot assigns June 2025 registered adults to 89 village origins. Of 387,629 residents, 271,482 were aged 18–64 and 116,147 were 65 or older. Everyone stays in the denominator, including 9,983 residents with no modeled network route to existing services. [CL-008/017]')
para('A0 uses straight lines at 4.8 km/h. A1 follows the street network at the same speed. A2 changes only the older group’s speed to 3.0 km/h. These speeds are assumptions. At 15 minutes, existing coverage falls from 100% to 93.62% to 91.03%. The last step removes 10,016 older residents from modeled reach. [CL-017/018 · EV-0026]')
section('02    What changes after three sites are added?')
para('Each model maximizes covered adults with the same 282 candidates and three equal-cost sites. Freeze each first optimum, then score all plans under A2 at 15 minutes. A2 has an advantage by construction. It is a reference scenario with no field calibration. [CL-014/019 · EV-0019, 0029–0034]')
label(46,y,'FIG 1     Additional adults covered over the existing A2 baseline of 352,865',10,ink,'Helvetica-Bold')
y-=25
for r in rows(24,'scores')[1:4]:
    label(46,y,r['model'])
    c.setFillColor(teal if r['model']=='A2' else '#537497')
    c.rect(83,y-1,int(r['gain'])/55,11,stroke=0,fill=1)
    label(398,y,f"+{int(r['gain']):,}   /   {int(r['covered']):,} total")
    y-=22
para('Source   RUN-20261227-024, scores.csv · CL-020 · EV-0035/0036. Bars start at zero.',9)
section('A difference in locations does not settle the question')
para('The A1 and A2 first solutions share one site (Jaccard 0.20). Matched sites average 927 m apart. Exhaustive enumeration found 39,249 optimal triples for A1 and eight for A2. All eight also maximize A0 and A1. A shared optimum could erase the observed reference loss. [CL-021/022]')
end()
page(2,'How stable are the frozen decisions?','Six one-at-a-time tests keep the selected sites in place.')
section('03    Compare each plan with a scenario-specific upper bound')
para('For each test, solve the same maximum coverage problem under that test’s conditions. Regret equals the optimum minus the frozen plan’s coverage, divided by 387,629 and multiplied by 100. A zero solver gap supports this comparison. The upper bound assumes hindsight. A planner cannot move sites between tests. [EV-0040–0046]')
para('Tests vary older walking speed (2.4 or 3.6 km/h), time limit (10 or 20 minutes), demand placement (residential proxy), or the existing clinic set (pilot only). The simple mean gives each test equal weight. It has no probability interpretation.')
section('FIG 2    Regret across scenarios, percentage points')
label(46,y,'Frozen plan',10)
label(150,y,'Mean   /   zero origin',10)
label(451,y,'Worst case',10)
y-=24
for r in rows(32,'summary'):
    if r['metric']!='regret_pp':continue
    label(46,y,r['plan'])
    c.setFillColor(teal if r['plan']=='A2' else '#537497')
    v=float(r['mean'])
    c.rect(150,y-1,v*61,11,stroke=0,fill=1)
    label(158+v*61,y,f'{v:.3f}')
    label(451,y,"%.3f"%float(r['max']))
    y-=23
para('Source   RUN-20261227-032, summary.csv · CL-024 · EV-0046. Lower values mean less loss.',9)
section('An aggregate advantage can hide an age gap')
para('The A2 first solution covered more people than A1 in five tests. With residential weighting both reached 98.43%, each 1.065 points below the optimum. At ten minutes, A2 reached 78.60% of older adults, 13.62 points below younger adults. Maximizing the total leaves this disparity unconstrained. [CL-025–027 · EV-0042/0045/0046]')
section('What a planner should check next')
para('Check tied plans against district-level older coverage before recommending sites. One tied A1 alternative gained 359 people overall under A2 while older coverage in Wanhua fell to 76.31%. A prospective tie rule needs fresh evaluation. [CL-022 · EV-0035/0036]')
para('The pilot mixes 2025 records with 2026 boundaries and OpenStreetMap data. Locations were resolved for 93 of 95 pilot records. Outside coverage is incomplete. Neither walking conditions nor capacity were measured. Results describe potential reach only. Utilization and health effects remain unknown. [CL-008/013 · EV-0011/0018]',10)
section('Related work and evidence trail')
para('Tang (2017), doi.org/10.1016/j.healthplace.2017.08.006, incorporates flows in Taipei. Lei (2026), doi.org/10.1016/j.jtrangeo.2026.104656, examines age and walking in Hong Kong. Scenario regret has precedent in MMCLPSU, p. 5. See D02, CL-001/004/007 for abstract and excerpt limits. Resolve CL and EV identifiers in control/claims.csv and control/evidence.csv. Network data © OpenStreetMap contributors, ODbL.',9)
end()
c.save()
