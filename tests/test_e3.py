import csv,json,hashlib,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
def folder(i):return ROOT/'results/runs'/f'RUN-20261227-{i:03}'
def read(i,name):
    with (folder(i)/name).open(encoding='utf8') as f:return list(csv.DictReader(f))

class StressTests(unittest.TestCase):
    def test_proxy_independent_multisource(self):
        import networkx as nx
        g=nx.Graph()
        for x in read(5,'edges.csv'):
            g.add_edge(x['u'],x['v'],weight=float(x['m']))
        facilities=read(9,'existing.csv')
        for x in facilities:
            if x['status']=='included':
                v=x['node']
                link=min(float(x['distance_m']),g.get_edge_data('source',v,{'weight':float('inf')})['weight'])
                g.add_edge('source',v,weight=link)
        proxy=read(25,'proxy.csv')
        p=json.loads((folder(31)/'plan.json').read_text())
        sites=read(9,'candidates.csv')
        plans={x['model']:x['sites'] for x in p['fixed']}
        plans['oracle']=[sites[i]['id'] for i in p['oracle']['selected']]
        plans['B0']=[]
        for name,chosen in plans.items():
            dist=nx.multi_source_dijkstra_path_length(g,['source',*chosen],cutoff=1200)
            for group,limit in [('adult',1200),('older',750)]:
                units=sum(int(x[group+'_units']) for x in proxy if dist.get(x['node'],float('inf'))+float(x['distance_m'])<=limit)
                row=next(x for x in read(31,'groups.csv') if x['plan']==name and x['group']==group and x['area']=='all')
                self.assertAlmostEqual(units/10000,float(row['covered']))
    def test_weights(self):
        weights=Counter()
        for x in read(25,'proxy.csv'):
            for g in ['adult','older']:weights[x['village'],g]+=int(x[g+'_units'])
        for x in read(9,'demand.csv'):
            for g in ['adult','older']:self.assertEqual(weights[x['village'],g],int(x[g])*10000)
    def test_matrix(self):
        cfg=json.loads((ROOT/'configs/E3.json').read_text(encoding='utf8'))
        scenarios=set()
        for i in range(26,32):
            p=json.loads((folder(i)/'plan.json').read_text())
            self.assertEqual(p['fixed'],cfg['fixed'])
            for plan in p['fixed']:
                self.assertEqual(hashlib.sha256((ROOT/plan['path']).read_bytes()).hexdigest(),plan['sha256'])
            scenarios.add(p['scenario'])
            self.assertEqual(p['gap'],0)
            self.assertEqual(p['oracle']['value'],p['oracle']['bound'])
            scores=read(i,'scores.csv')
            self.assertEqual([x['plan'] for x in scores],['B0','A0','A1','A2','oracle'])
            for row in scores:
                sub=[x for x in read(i,'groups.csv') if x['plan']==row['plan'] and x['area']!='all' and x['group']!='all']
                self.assertEqual(sum(float(x['denominator']) for x in sub),387629)
                self.assertAlmostEqual(sum(float(x['covered']) for x in sub),float(row['covered']))
                self.assertAlmostEqual(float(row['covered'])/387629,float(row['ratio']))
                if row['plan']!='B0':
                    self.assertAlmostEqual((p['oracle']['value']/p['scale']-float(row['covered']))*100/387629,float(row['regret_pp']))
        self.assertEqual(scenarios,set(cfg['heldout']))
    def test_village_scenarios(self):
        times=read(14,'times.csv')
        pilot={x['id'] for x in read(9,'existing.csv') if x['scope']=='pilot'}
        for i,kmh,limit in [(26,2.4,15),(27,3.6,15),(28,3,10),(29,3,20),(30,3,15)]:
            p=json.loads((folder(i)/'plan.json').read_text())
            for plan in p['fixed']:
                groups=[set(),set()]
                for x in times:
                    if x['kind']=='candidate' and x['site'] not in plan['sites']:continue
                    if i==30 and x['kind']=='existing' and x['site'] not in pilot:continue
                    for j,speed in enumerate((4.8,kmh)):
                        if float(x['metres'])<=limit*speed*1000/60:groups[j].add(x['village'])
                expected=sum(int(x[g]) for x in read(9,'demand.csv') for j,g in enumerate(['adult','older']) if x['village'] in groups[j])
                self.assertEqual(expected,float(next(x['covered'] for x in read(i,'scores.csv') if x['plan']==plan['model'])))
