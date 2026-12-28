import hashlib
from pathlib import Path
import unittest
from tools.history_blob import historical_bytes

class HistoricalEvidence(unittest.TestCase):
    def test_local_snapshot(self):
        root=Path(__file__).resolve().parents[1]
        key='git/1f80d03c5f9eaa7d578e87c72b93031807b4d7a1/portfolio/Clinics.html'
        digest='0995e5c80684bf87fb902bbdd04041a0d03ad5d8ab40d752f3def8d14f8d6410'
        self.assertEqual(hashlib.sha256(historical_bytes(root,key,digest)).hexdigest(),digest)
        for path,expected in [(key,'0'*64),(key+'/../x',digest),(key.replace('Clinics','missing'),digest)]:
            with self.assertRaises(ValueError):
                historical_bytes(root,path,expected)
