import unittest
import numpy as np
from src.network import fields, deltas, packed

class PBFTests(unittest.TestCase):
    def test_varint(self):
        self.assertEqual(list(packed(bytes([0,127,128,1,172,2]))),[0,127,128,300])
    def test_zigzag_accumulation(self):
        np.testing.assert_array_equal(deltas(bytes([20,5,1,4])),[10,7,6,8])
    def test_tag_types(self):
        self.assertEqual(list(fields(bytes([8,42,18,2,65,66]))),[(1,42),(2,b'AB')])
    def test_truncation(self):
        with self.assertRaises(AssertionError):
            list(fields(bytes([18,3,65,66])))
