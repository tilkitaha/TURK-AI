import unittest
from turkai.dialect import REGIONS,normalize_variant,predict_variant,vocabulary_example
class DialectTests(unittest.TestCase):
    def test_regions(self): self.assertEqual(len(REGIONS),8)
    def test_example(self): self.assertEqual(vocabulary_example('Nörüyon?'),'ne yapıyorsun')
    def test_no_unconfirmed_rewrite(self): self.assertEqual(normalize_variant('nörüyon'),'nörüyon')
    def test_confirmed(self): self.assertEqual(predict_variant('sesi bi kıs',{'sesi bi kıs':'sesi kıs'}).intent,'volume_down')
    def test_negation(self): self.assertEqual(predict_variant('sesi kısma',{'sesi kısma':'sesi kıs'}).intent,'clarify')
