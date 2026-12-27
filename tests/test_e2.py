import csv,itertools,json,math,unittest
from pathlib import Path
import numpy as np

class E2Audit(unittest.TestCase):
    def test_reference(self):
        root=Path(__file__).resolve().parents[1]/'results'/'runs'
        def path(i):return root/f'RUN-20261227-{i:03}'
        def read(i,f):
            with (path(i)/f).open(encoding='utf8') as h:return list(csv.DictReader(h))
        scores=read(24,'scores.csv')
        self.assertEqual(scores[0]['regret_pp'],'')
        weights={(v['village'],g):int(v[g]) for v in read(9,'demand.csv') for g in ('adult','older')}
        sites=[s['id'] for s in read(9,'candidates.csv')]
        arrays=[]
        for j in range(3):
            fixed=set()
            new={s:set() for s in sites}
            for x in read(12+j,'times.csv'):
                dest=fixed if x['kind']=='existing' else new[x['site']]
                for g in ('adult','older'):
                    if float(x[g+'_min'])<=15:dest.add((x['village'],g))
            if j==2:
                for i,row in enumerate(scores[1:],17):
                    p=json.loads((path(i)/'plan.json').read_text())
                    total=sum(weights[x] for x in fixed.union(*(new[s] for s in p['sites'])))
                    self.assertEqual(total,int(row['covered']))
                    self.assertAlmostEqual(float(row['regret_pp']),100*(int(scores[3]['covered'])-total)/sum(weights.values()))
            missed=sorted(weights.keys()-fixed)
            arrays.append((np.array([[x in new[s] for x in missed] for s in sites],dtype=bool),np.array([weights[x] for x in missed],dtype=np.int64)))
        # Independent direct enumeration. Do not group equivalent candidate signatures.
        combos=itertools.combinations(range(len(sites)),3)
        gains=[]
        while batch:=list(itertools.islice(combos,50000)):
            i,j,k=np.array(batch).T
            gains.append(np.column_stack([(a[i]|a[j]|a[k])@w for a,w in arrays]))
        all_gains=np.vstack(gains)
        self.assertEqual(len(all_gains),math.comb(len(sites),3))
        for i,row in enumerate(read(24,'ties.csv')):
            ref=all_gains[all_gains[:,i]==all_gains[:,i].max(),2]
            self.assertEqual([len(ref),min(ref),max(ref),int((ref==all_gains[:,2].max()).sum())],
                             [int(row[k]) for k in ('optimal_triples','min_ref_gain','max_ref_gain','also_ref_optimal')])
