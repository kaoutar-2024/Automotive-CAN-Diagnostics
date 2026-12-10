import unittest
from simulator import analyze, generate


class AnalyzerTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(analyze([{'sample': 0, 'value': 20}]), [])

    def test_anomalies(self):
        self.assertEqual([x['type'] for x in analyze(generate())], ['missing_sample', 'range_violation'])
