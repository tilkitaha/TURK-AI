import unittest
from turkai.core import normalize,predict_rules,Prediction
class CoreTests(unittest.TestCase):
    def test_alarm(self): self.assertEqual(predict_rules('Saat 07:30 alarm kur').slots,{'hour':7,'minute':30})
    def test_casing(self): self.assertEqual(normalize('I İ'),'ı i')
    def test_fullmatch(self): self.assertEqual(predict_rules('Örnek Wi-Fi aç').intent,'clarify')
    def test_guard(self): self.assertEqual(predict_rules('Wi-Fi açma').intent,'clarify')
    def test_schema(self):
        with self.assertRaises(ValueError): Prediction('alarm_set',{'hour':25,'minute':0})
    def test_unicode(self): self.assertEqual(normalize('I\u0307'),'i')
