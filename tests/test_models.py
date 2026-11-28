import unittest
from turkai.core import Prediction
from turkai.llm import hybrid,parse_output
from turkai.ml import train,predict_ml
class ModelTests(unittest.TestCase):
    def test_fallback(self): self.assertEqual(hybrid('Wi-Fi aç lütfen',lambda _:Prediction('wifi_on')).intent,'wifi_on')
    def test_guard_precedes_provider(self): self.assertEqual(hybrid('Wi-Fi açma',lambda _:self.fail('Unexpected provider call')).intent,'clarify')
    def test_invalid(self): self.assertEqual(parse_output('{"intent":"alarm_set","hour":9,"minute":0,"reason":"x"}','Saat 07:30 alarm kur').intent,'clarify')
    def test_valid(self): self.assertEqual(parse_output('{"intent":"alarm_set","hour":7,"minute":30,"reason":"x"}','Saat 07:30 alarm kur').intent,'alarm_set')
    def test_ml(self): self.assertIn(predict_ml('Wi-Fi aç',train()).intent,('wifi_on','clarify'))
