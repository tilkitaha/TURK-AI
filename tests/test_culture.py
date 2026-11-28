import unittest
from turkai.core import predict_rules
from turkai.culture import LanguageProfile, render, suggest_locale
class CultureTests(unittest.TestCase):
    def setUp(self): self.pred=predict_rules('Saat 07:30 alarm kur')
    def test_no_consent(self):
        self.assertEqual(render(self.pred,LanguageProfile(False,'en-US','US','friendly')),render(self.pred))
    def test_explicit_locale_over_region(self):
        self.assertIn('07:30',render(self.pred,LanguageProfile(True,'tr-TR','US')))
    def test_us_format(self):
        self.assertIn('7:30 AM',render(self.pred,LanguageProfile(True,'en-US')))
    def test_region_not_stereotype(self):
        self.assertEqual(render(self.pred,LanguageProfile(True,region='TR-06')),render(self.pred,LanguageProfile(True,region='TR-35')))
    def test_no_region_export(self):
        self.assertNotIn('region',LanguageProfile(True,region='TR-06').public_context())
    def test_suggestion_only(self):
        self.assertEqual(suggest_locale('GB'),'en-GB')
        self.assertIsNone(suggest_locale('PL'))
    def test_no_false_execution(self):
        self.assertIn('no device action',render(self.pred,LanguageProfile(True,'en-US',detail='detailed')))
    def test_tone(self):
        self.assertNotEqual(render(self.pred,LanguageProfile(True,tone='formal')),render(self.pred,LanguageProfile(True,tone='friendly')))
