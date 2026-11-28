import unittest
from turkai.regional import analyze,research_stratum,EXAMPLES
from turkai.culture import LanguageProfile
class RegionalTests(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(analyze('Saat 07:30 alarm kur').prediction.slots,{'hour':7,'minute':30})
    def test_unconfirmed(self):
        r=analyze('hele bi sesi kıs')
        self.assertFalse(r.applied)
        self.assertEqual(r.prediction.intent,'clarify')
    def test_confirmed(self):
        r=analyze('hele bi sesi kıs',confirmed=True)
        self.assertTrue(r.applied)
        self.assertEqual(r.prediction.intent,'volume_down')
    def test_all_aliases(self):
        from turkai.core import predict_rules
        for raw,canonical in EXAMPLES.items():
            with self.subTest(raw=raw):
                self.assertEqual(analyze(raw,confirmed=True).prediction.intent,predict_rules(canonical).intent)
    def test_negation(self):
        self.assertEqual(analyze('hele bi sesi kısma',confirmed=True).prediction.intent,'clarify')
    def test_invalid_time(self):
        self.assertEqual(analyze('25:90 alarm kur',confirmed=True).prediction.intent,'clarify')
    def test_region_invariance(self):
        a=analyze('sesi bi kıs',LanguageProfile(True,region='ege'),True)
        b=analyze('sesi bi kıs',LanguageProfile(True,region='karadeniz'),True)
        self.assertEqual(a.prediction,b.prediction)
    def test_no_consent(self):
        self.assertEqual(research_stratum('ege',False),'unknown')
    def test_unknown(self):
        self.assertEqual(research_stratum('mixed',True),'unknown')
