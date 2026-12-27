import unittest
from src.mclp import solve
from src.travel import network
from pathlib import Path
from tempfile import TemporaryDirectory

class P2(unittest.TestCase):
    def test_union(self):
        r=solve([7,5,4,3],[1,0,0,0],[[1,0,0],[1,1,0],[0,1,1],[0,0,1]],1,{'threads':1})
        self.assertEqual(r['value'],16)
        self.assertEqual(r['selected'],[1])
    def test_zero_and_budget(self):
        self.assertEqual(solve([3],[1],[[0]],0,{})['value'],3)
        with self.assertRaises(ValueError):solve([3],[1],[[0]],2,{})
    def test_connectors_and_disconnect(self):
        with TemporaryDirectory() as tmp:
            a,b=Path(tmp)/'n',Path(tmp)/'e'
            a.write_text('node\n1\n2\n3\n')
            b.write_text('u,v,m,oneway_foot\n1,2,1190,no\n1,2,1210,no\n')
            pins=[dict(node=k,distance_m=5) for k in ('1','2','3','')]
            m=network(a,b,pins,pins)
            self.assertEqual(m[0,1]/80,15)
            self.assertEqual(m[0,2],float('inf'))
            self.assertEqual(m[3,1],float('inf'))
