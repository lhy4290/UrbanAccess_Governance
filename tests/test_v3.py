"""v3 set enumeration, scenario scoring and run gates. Synthetic data only, no project result is computed."""
import csv,hashlib,itertools,json,math,sys,tempfile,unittest
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tools')]
import shapely
import access,ambiguity,first,holdout,residential,sets,v3_run,v3_summary,villages
from mclp import solve
OPT=dict(time_limit=60,threads=1,random_seed=42,mip_rel_gap=0,mip_abs_gap=0)

def brute(mass,near):
    return np.array([int(mass[near[:,list(c)].any(axis=1)].sum()) for c in itertools.combinations(range(near.shape[1]),3)])

def table(path):
    with open(path,encoding='utf8',newline='') as f:return list(csv.DictReader(f))

def write(path,rows):
    with open(path,'w',encoding='utf8',newline='') as f:w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)

class SetTests(unittest.TestCase):
    def test_hand_case_with_ties(self):
        # Site 0 covers 5, sites 1 and 2 both cover the same 3, site 3 covers 2, site 4 covers nobody.
        mass=np.array([5,3,2]);near=np.array([[1,0,0,0,0],[0,1,1,0,0],[0,0,0,1,0]],dtype=bool)
        g=sets.gains(mass,near);best=g==g.max()
        self.assertEqual(int(g.max()),10)
        self.assertEqual([sets.triple(int(r),5) for r in np.flatnonzero(best)],[(0,1,3),(0,2,3)])
        self.assertEqual(sets.triple(int(np.argmax(best)),5),(0,1,3))

    def test_matches_brute_force_order_and_solver(self):
        rng=np.random.default_rng(7)
        for p in (.05,.2,.5):
            mass=rng.integers(0,40_000_000,60);near=rng.random((60,13))<p;g=sets.gains(mass,near)
            np.testing.assert_array_equal(g,brute(mass,near))
            sets.check(mass,near,int(g.max()),OPT)
        order=list(itertools.combinations(range(13),3))
        self.assertEqual([sets.triple(r,13) for r in range(len(order))],order)
        self.assertEqual([sets.position(c[::-1],13) for c in order],list(range(len(order))))

    def test_wrong_optimum_is_caught(self):
        near=np.eye(4,dtype=bool)
        with self.assertRaises(AssertionError):sets.check(np.array([4,3,2,1]),near,8,OPT)

    def test_near_optimal_boundary_is_exact(self):
        g=np.array([1000,999,995,994])
        self.assertEqual([int(sets.within(g,1000,x).sum()) for x in ('0','0.1','0.5','0.6')],[1,2,3,4])
        # One person beyond the limit is out even where a float percentage would round.
        self.assertEqual(int(sets.within(np.array([10**12,10**12-10**9,10**12-10**9-1]),10**12,'0.1').sum()),2)

    def test_reduce_conserves_people(self):
        rng=np.random.default_rng(1);w=rng.integers(0,1000,(50,2));near=rng.random((100,20))<.1;covered=rng.random(100)<.3
        fixed,mass,a=sets.reduce(w,covered,near)
        self.assertEqual(fixed+int(mass.sum()),int(w.sum()))
        np.testing.assert_array_equal(sets.gains(mass,a),brute(w.ravel()[~covered],near[~covered]))

    def test_saturated_model_ties_everything(self):
        g=sets.gains(np.array([7]),np.zeros((1,6),dtype=bool))
        self.assertEqual((int(g.max()),int((g==g.max()).sum())),(0,20))

    def test_no_common_optimum(self):
        a=np.array([[1,1,1,0,0,0]],dtype=bool);mass=np.array([1,1,1])
        x=sets.gains(mass,np.eye(3,6,dtype=bool));y=sets.gains(mass,np.eye(3,6,3,dtype=bool))
        self.assertEqual(int(((x==x.max())&(y==y.max())).sum()),0)
        z=sets.gains(np.array([1]),a);self.assertTrue(((x==x.max())<=(z==z.max())).all())

    def test_zero_sites_and_unreachable(self):
        self.assertEqual(solve([4,6],[1,0],[[0,0],[1,0]],0,OPT)['value'],4)
        inf=np.full((1,4),np.inf);self.assertFalse(sets.reach([inf,inf],[4.8,3.],15).any())

    def test_reach_uses_group_speed(self):
        m=np.array([[750.,751.,1200.,1201.]])
        np.testing.assert_array_equal(sets.reach([m,m],[4.8,3.],15),[[1,1,1,0],[1,0,0,0]])

    def test_full_size_benchmark(self):
        rng=np.random.default_rng(3);near=rng.random((3000,282))<.03;mass=rng.integers(0,10**6,3000)
        g=sets.gains(mass,near);self.assertEqual(len(g),3697960)
        for r in rng.integers(0,len(g),50):
            self.assertEqual(int(g[r]),int(mass[near[:,list(sets.triple(int(r),282))].any(axis=1)].sum()))

class FileTests(unittest.TestCase):
    """A small street. Villages at 0 and 1000 m, joined by a 600 m stair and a parallel 900 m street."""
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.d=Path(self.temp.name)
        write(self.d/'nodes.csv',[dict(node=i,x3826=x,y3826=0) for i,x in [(1,0),(2,600),(3,1000),(20,1400),(100,1800),(9,5000)]])
        edge=lambda u,v,m,h:dict(u=u,v=v,m=m,way=1,highway=h,bridge='',oneway_foot='')
        write(self.d/'edges.csv',[edge(1,2,600,'steps'),edge(1,2,900,'residential'),edge(2,3,400,'residential'),edge(3,20,400,'residential'),edge(20,100,400,'steps')])
        place=lambda v,x,n,a,o:dict(village=v,adult=a,older=o,x=x,y=0,node=n,distance_m=0)
        write(self.d/'demand.csv',[place('63000030001',0,1,100,50),place('63000070001',1000,3,200,80),place('63000070002',5000,9,30,40)])
        write(self.d/'existing.csv',[dict(id='c',scope='other_taipei',status='included',x=1800,y=0,node=100,distance_m=0)])
        write(self.d/'candidates.csv',[dict(id=i,x=x,y=0,cost=1) for i,x in [(100,1800),(20,1400),(3,1000),(2,600)]])
    def tearDown(self):self.temp.cleanup()
    def inputs(self,*names):return [str(self.d/(n+'.csv')) for n in names]

    def test_input_order_does_not_change_the_plan(self):
        _,w,scale,_,c=sets.load(*self.inputs('demand','candidates','existing'))
        self.assertEqual([x['id'] for x in c],['2','3','20','100']);self.assertEqual((int(w.sum()),scale),(500,1))

    def test_stairs_removed_before_parallel_edges_merge(self):
        orig,_,_,_,c=sets.load(*self.inputs('demand','candidates','existing'));f=self.inputs('nodes','edges')
        self.assertEqual(sets.walk(*f,orig,c)[0,0],600)
        dropped=sets.walk(*f,orig,c,('steps',))
        self.assertEqual(dropped[0,0],900);self.assertTrue(np.isinf(dropped[0,3]))
        both=holdout.distances(dict(older_drop=['steps']),orig,c,*f)
        self.assertEqual([m[0,0] for m in both],[600,900])

    def config(self):
        m=json.loads((ROOT/'configs/V3.json').read_text('utf8'));m.update(status='approved',population=[330,170],candidates=4,pending=[],approval='TEST');return m

    def test_sets_then_frozen_scoring(self):
        out=self.d/'run';out.mkdir();cfg=self.config();(out/'config.json').write_text(json.dumps(cfg))
        files=self.inputs('demand','candidates','existing','nodes','edges');sets.main(out,'P',*files)
        rows=table(out/'sets.csv');self.assertEqual(len(rows),9);self.assertTrue(all(r['feasible']=='4' for r in rows))
        sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
        ent=lambda p,**k:dict(k,path=str(p),sha256=sha(p))
        lock=dict(plans=[ent(out/f'plan_{m}.json',id='T1-P-'+m) for m in ('A0','A1','A2')],sets=[ent(out/f'members_{m}_15.npy',version='P',model=m) for m in ('A0','A1','A2')])
        run=self.d/'h';run.mkdir();(run/'config.json').write_text(json.dumps(cfg));(run/'frozen.json').write_text(json.dumps(lock))
        holdout.main(run,'H7','P',*files)
        b={r['set']:r for r in table(run/'bounds.csv')};s={r['plan']:r for r in table(run/'scores.csv')}
        self.assertEqual(set(s),{'B0','T1-P-A0','T1-P-A1','T1-P-A2'})
        for m in ('A0','A1','A2'):
            self.assertLessEqual(float(b[m]['min_regret_pp']),float(s['T1-P-'+m]['regret_pp']));self.assertGreaterEqual(float(b[m]['max_regret_pp']),float(s['T1-P-'+m]['regret_pp']))
        # The isolated village is never dropped from the denominator.
        g=next(r for r in table(run/'groups.csv') if (r['plan'],r['area'],r['group'])==('B0','all','older'));self.assertEqual((float(g['denominator']),float(g['unreachable'])),(170,170))
        villages.main(run,'villages','P',*files);v=table(run/'villages.csv');self.assertEqual(len(v),15*4*3*2)
        for g in table(run/'groups.csv'):
            if g['area']=='all' and g['group']!='all':self.assertAlmostEqual(sum(float(x['covered']) for x in v if (x['scenario'],x['plan'],x['group'])==('H7',g['plan'],g['group'])),float(g['covered']))
        (out/'plan_A2.json').write_text('{}')
        with self.assertRaisesRegex(ValueError,'frozen file changed'):holdout.main(run,'H7','P',*files)

    def test_access_counts_and_reconciliation(self):
        out=self.d/'a';out.mkdir();(out/'config.json').write_text(json.dumps(self.config()))
        files=self.inputs('demand','candidates','existing','nodes','edges');access.main(out,'P',*files)
        rows=table(out/'coverage.csv');self.assertEqual(len(rows),3*5*9)
        pick=lambda m,t,g:float(next(r for r in rows if (r['model'],r['minutes'],r['area'],r['group'])==(m,str(t),'all',g))['covered'])
        # The clinic is 800 m from the second village, 1800 m straight and by network from the first.
        self.assertEqual([pick('A2',15,'adult'),pick('A2',15,'older'),pick('A1',15,'older'),pick('A0',30,'all')],[200,0,80,430])
        old=[dict(model=r['model'],area=r['area'],group=r['group'],threshold_min=r['minutes'],covered=int(float(r['covered'])),denominator=int(float(r['denominator'])),unreachable=int(float(r['unreachable']))) for r in rows]
        write(self.d/'old.csv',old);access.main(out,'P',*files,self.d/'old.csv')
        self.assertEqual(json.loads((out/'qa.json').read_text())['differences'],0)
        old[0]['covered']+=1;write(self.d/'old.csv',old[:-1]);access.main(out,'P',*files,self.d/'old.csv')
        self.assertEqual(json.loads((out/'qa.json').read_text())['differences'],2)

    def test_ambiguity_matches_sets(self):
        files=self.inputs('demand','candidates','existing','nodes','edges');out=[self.d/'s',self.d/'t']
        for o in out:o.mkdir();(o/'config.json').write_text(json.dumps(self.config()))
        sets.main(out[0],'P',*files);ambiguity.main(out[1],'P',*files)
        size={(r['minutes'],r['model']):r['optimal_sets'] for r in table(out[0]/'sets.csv')};rows=table(out[1]/'bounds.csv');self.assertEqual(len(rows),27)
        for r in rows:
            self.assertEqual(r['members'],size[r['minutes'],r['set']]);self.assertTrue(float(r['min_regret_pp'])<=float(r['t1_regret_pp'])<=float(r['max_regret_pp']))
            if r['set']==r['judged_by']:self.assertEqual(float(r['max_regret_pp']),0)
        t1=json.loads((out[1]/'qa.json').read_text())['t1']
        for m in t1:self.assertEqual(t1[m],json.loads((out[0]/f'plan_{m}.json').read_text())['sites'])

class ResidentialTests(unittest.TestCase):
    def test_points_are_added_only_when_v2_geometry_matches(self):
        village={'v':shapely.box(0,0,10,10)};house={5:shapely.box(8,2,14,6)};part=house[5].intersection(village['v']);p=part.representative_point()
        row=dict(village='v',way='5',area_m2=str(part.area),node='1',distance_m=repr(math.dist((p.x,p.y),(0,0))),adult_units='7',older_units='3')
        out,worst=residential.locate([row],house,village,{'1':(0,0)})
        self.assertEqual(out,[['v','5','8.0','1',row['distance_m'],'7','3',p.x,p.y]]);self.assertEqual(worst,[0,0])
        for bad in (dict(row,area_m2='9'),dict(row,distance_m='1')):
            with self.assertRaises(ValueError):residential.locate([bad],house,village,{'1':(0,0)})

    def test_outline_is_read_from_osm_blocks(self):
        def varint(n):
            out=b''
            while n>127:out+=bytes([n&127|128]);n>>=7
            return out+bytes([n])
        delta=lambda v:b''.join(varint((d<<1)^(d>>63)) for d in np.diff(v,prepend=0).tolist())
        def message(*parts):return b''.join(varint(k<<3|(2 if isinstance(v,bytes) else 0))+(varint(len(v))+v if isinstance(v,bytes) else varint(v)) for k,v in parts)
        lon,lat=[121.5,121.501,121.501,121.5],[25.03,25.03,25.031,25.031]
        dense=message((1,delta([10,11,12,13])),(8,delta([round(v*1e7) for v in lat])),(9,delta([round(v*1e7) for v in lon])))
        way=lambda i:message((1,i),(8,delta([10,11,12,13,10])));keep=residential.blocks
        residential.blocks=lambda _:[([],message((2,dense))),([],message((3,way(5)),(3,way(6))))]
        try:got=residential.outlines('',{5})
        finally:residential.blocks=keep
        self.assertEqual(list(got),[5]);self.assertAlmostEqual(got[5].area/(100.9*110.8),1,places=2)

class FirstPlanTests(unittest.TestCase):
    def test_replay_flags_a_different_v2_plan(self):
        # Three independent villages. Site 1-3 cover one each, the rest cover nobody, so the optimum is unique.
        w=np.array([5.,4.,3.]);b=np.full(3,99.);a=np.full((3,6),99.);a[[0,1,2],[0,1,2]]=1;keep=first.inputs
        first.inputs=lambda *_:(w,b,a,list('123456'),None,None)
        try:
            with tempfile.TemporaryDirectory() as t:
                d=Path(t);cfg=json.loads((ROOT/'configs/V3.json').read_text('utf8'));cfg['status']='approved';(d/'config.json').write_text(json.dumps(cfg));old=[]
                for m,s in (('A0','123'),('A1','123'),('A2','124')):
                    p=d/(m+'.json');p.write_text(json.dumps(dict(model=m,sites=list(s),covered=12,existing=0)));old.append(p)
                first.main(d,'P','','','','','',*old)
                self.assertEqual([r['same_sites_as_v2'] for r in table(d/'replay.csv')],['1','1','0'])
                self.assertEqual([float(r['regret_pp_under_A2']) for r in table(d/'replay.csv')],[0,0,0])
        finally:first.inputs=keep

class RuleTests(unittest.TestCase):
    def test_verdict_limits(self):
        self.assertEqual([v3_summary.verdict(x) for x in (0,1,3,4,6)],['not supported','mixed','mixed','supported','supported'])
    def test_trade_off_needs_both_leads(self):
        p=lambda n,r,o:dict(plan=n,ratio=r,older=o)
        self.assertEqual(len(v3_summary.tradeoffs([p('a',.96,.90),p('b',.95,.91)])),1)
        self.assertEqual(v3_summary.tradeoffs([p('a',.96,.90),p('b',.95,.90)])+v3_summary.tradeoffs([p('a',.96,.92),p('b',.95,.91)]),[])
    def test_versions_must_agree(self):
        scores={};bounds={}
        for v in 'PR':
            for s in v3_summary.RESERVED:
                for m,t in (('A0',3),('A1',2),('A2',0)):
                    bounds[v,s,m]=dict(max_regret_pp=t,min_regret_pp=0);k=f'T1-{v}-{m}';scores[v,s,k]=dict(plan=k,regret_pp=t if v=='P' else 0,ratio=.9,older=.9)
        rows,end=v3_summary.decide(scores,bounds);both={x['rule']:x['verdict'] for x in end if x['version']=='both'}
        self.assertEqual(len(rows),14);self.assertEqual(both,{'RQ3-a sets':'supported','RQ3-b T1 plans':'depends on demand location','RQ4 trade-off':'not supported'})

class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.d=Path(self.temp.name)
        for x in ('control','configs'):(self.d/x).mkdir()
        self.cfg=json.loads((ROOT/'configs/V3.json').read_text('utf8'));self.cfg.update(status='approved',pending=[],approval='TEST')
        (self.d/'plan.json').write_text('{}');h=hashlib.sha256(b'{}').hexdigest();one=dict(path='plan.json',sha256=h)
        self.lock=dict(plans=[one],sets=[one])
    def tearDown(self):self.temp.cleanup()
    def why(self,what,g8='accepted',g9='accepted',task='in_progress',freeze=True):
        (self.d/v3_run.CONFIG).write_text(json.dumps(self.cfg));paths=[v3_run.CONFIG]
        if freeze:(self.d/v3_run.FROZEN).write_text(json.dumps(self.lock));paths.append(v3_run.FROZEN)
        write(self.d/'control/evidence.csv',[dict(path=p,status='verified',sha256=v3_run.sha(self.d/p)) for p in paths])
        write(self.d/'control/gates.csv',[dict(gate_id='G8',status=g8),dict(gate_id='G9',status=g9)])
        write(self.d/'control/tasks.csv',[dict(task_id=t,status=task) for t in ('T072','T073','T075','T076','T078','T079')])
        return v3_run.blocks(self.d,what)
    def test_open_when_everything_is_approved(self):
        for x in ('coords','access','first','sets','SLOW_2_4','H1','H7'):self.assertEqual(self.why(x),[])
    def test_gates_block(self):
        self.assertIn('G8 is not accepted',self.why('sets',g8='not_started'))
        for x in ('coords','access','first','sets'):
            self.assertEqual(self.why(x,g9='not_started',freeze=False),[]);self.assertIn('G8 is not accepted',self.why(x,g8='in_review'))
        for x in ('H1','H7','SLOW_2_4'):self.assertIn('G9 is not accepted',self.why(x,g9='in_review'))
        self.assertIn('T079 is not in progress',self.why('H3',task='not_started'))
    def test_missing_or_changed_freeze_blocks(self):
        self.assertIn('plans and sets are not frozen',self.why('H1',freeze=False))
        (self.d/'plan.json').write_text('{ }');self.assertIn('frozen file changed: plan.json',self.why('H1'))
    def test_draft_and_pending_block(self):
        self.cfg['pending']=['x'];self.assertIn('config has pending decisions',self.why('sets'))
        self.cfg['status']='draft';self.assertIn('config is not approved',self.why('sets'))
    def test_inputs_keep_versions_apart(self):
        self.assertEqual(v3_run.inputs('access','P')[0],'DS-20261227-019');self.assertEqual(v3_run.inputs('H1','R','DS-X')[0],'DS-X')
        self.assertEqual(len(v3_run.inputs('access','R','DS-X')),5)
        for bad in (('sets','R'),('sets','R','DS-20261227-035'),('sets','P','DS-X'),('first','R','DS-X'),('coords','P'),('sets','Q')):
            with self.assertRaises(ValueError):v3_run.inputs(*bad)
    def test_raw_snapshot_only_for_data_preparation(self):
        raw=dict(kind='raw',status='registered')
        self.assertTrue(v3_run.usable(raw,'E0-R'));self.assertFalse(v3_run.usable(raw,'E2-A'));self.assertFalse(v3_run.usable(dict(raw,status='qa_failed'),'E0-R'))
    def test_parallel_writers_keep_every_row(self):
        import os
        from concurrent.futures import ThreadPoolExecutor
        write(self.d/'control/runs.csv',[dict(run_id='R0',status='old')]);here=os.getcwd();os.chdir(self.d)
        try:
            with ThreadPoolExecutor(8) as pool:list(pool.map(lambda i:v3_run.store(dict(run_id=f'R{i}',status='new')),range(1,25)))
        finally:os.chdir(here)
        self.assertEqual({r['run_id'] for r in table(self.d/'control/runs.csv')},{f'R{i}' for i in range(25)});self.assertFalse((self.d/'control/runs.lock').exists())
    def test_unknown_job(self):
        with self.assertRaises(ValueError):self.why('H99')
    def test_scenarios_match_protocol(self):
        limit={x['id']:[round(v*1000/60*x['minutes']) for v in x['speeds_kmh']][::-1] for x in self.cfg['scenarios'] if x['role']=='reserved'}
        self.assertEqual(limit,dict(H1=[675,1200],H2=[825,1200],H3=[650,1040],H4=[850,1360],H5=[585,1040],H6=[935,1360],H7=[750,1200]))

if __name__=='__main__':unittest.main()
