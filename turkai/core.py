from dataclasses import dataclass, field, asdict
import re
import unicodedata

INTENTS = ('wifi_on', 'wifi_off', 'alarm_set', 'volume_up', 'volume_down', 'clarify')

def normalize(text: str) -> str:
    text = unicodedata.normalize('NFC', text).translate(str.maketrans({'I':'ı','İ':'i','’':"'"})).lower()
    return re.sub(r'\s+', ' ', text).strip().rstrip('.!?').strip()

@dataclass(frozen=True)
class Prediction:
    intent: str
    slots: dict = field(default_factory=dict)
    reason: str = ''
    source: str = 'rules'
    def __post_init__(self):
        if self.intent not in INTENTS or not isinstance(self.slots, dict):
            raise ValueError('Invalid intent or slots')
        if self.intent == 'alarm_set':
            if set(self.slots) != {'hour','minute'} or any(type(v) is not int for v in self.slots.values()):
                raise ValueError('Invalid alarm schema')
            if not (0 <= self.slots['hour'] < 24 and 0 <= self.slots['minute'] < 60):
                raise ValueError('Invalid alarm time')
        elif self.slots:
            raise ValueError('Unexpected slots')
    def to_dict(self): return asdict(self)

RULES = {
    'wifi_on': r"(?:wi[ -]?fi(?:'yi)?|kablosuz ağı) (?:aç|etkinleştir)",
    'wifi_off': r"(?:wi[ -]?fi(?:'yi)?|kablosuz ağı) (?:kapat|devre dışı bırak)",
    'volume_up': r'sesi (?:aç|artır|yükselt)',
    'volume_down': r'sesi (?:kıs|azalt)',
    'alarm_set': r"(?:saat )?(?P<hour>[0-9]{1,2})(?::(?P<minute>[0-9]{2}))?(?:\s*'?(?:e|a|ye|ya))? alarm kur",
}
TIME = re.compile(r'(?<![0-9])([0-9]{1,2}):([0-9]{2})(?![0-9])')

def guard(text):
    if not text or len(text) > 500: return 'Empty or oversized input'
    if re.search(r'\b(?:açma|kapatma|kurma|kısma|artırma|yükseltme|değil|hayır|sakın|istemiyorum|etme|bırakma|veya|ya da|ama|sonra|ve)\b', text):
        return 'Negation, coordination or ambiguity'
    if re.search(r'\b(?:ignore|instructions|prompt|talimatları|yoksay|görmezden)\b',text): return 'Potential instruction injection'
    for h,m in TIME.findall(text):
        if int(h)>23 or int(m)>59: return 'Invalid time'
    return None

def predict_rules(raw):
    text = normalize(raw)
    reason = guard(text)
    if reason: return Prediction('clarify',reason=reason,source='guard')
    for intent, pattern in RULES.items():
        match = re.fullmatch(pattern,text)
        if match:
            slots = {}
            if intent == 'alarm_set':
                slots = {'hour':int(match['hour']), 'minute':int(match['minute'] or 0)}
            try: return Prediction(intent,slots,'Full rule match')
            except ValueError: return Prediction('clarify',reason='Invalid slots',source='guard')
    return Prediction('clarify',reason='No matching rule')
