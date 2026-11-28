"""Illustrative regional vocabulary, not a dialect classifier."""
from turkai.core import normalize,predict_rules
# Broad, overlapping research categories, not linguistic boundaries.
REGIONS = {
    'istanbul': 'İstanbul / standart Türkçe',
    'marmara': 'Marmara / Trakya',
    'ege': 'Ege / Batı Anadolu',
    'akdeniz': 'Akdeniz',
    'ic_anadolu': 'İç Anadolu',
    'karadeniz': 'Karadeniz',
    'dogu_anadolu': 'Doğu Anadolu',
    'guneydogu': 'Güneydoğu Anadolu',
}
# Illustrative colloquial forms; shared across regions, not diagnostic.
ALIASES = {
    'napıyon': 'ne yapıyorsun',
    'nörüyon': 'ne yapıyorsun',
    'geliyom': 'geliyorum',
    'geliyrum': 'geliyorum',
    'geliyem': 'geliyorum',
    'gidiyom': 'gidiyorum',
    'hele bi': 'bir',
}
def normalize_variant(text, confirmed_aliases=None):
    """Exact, user-confirmed whole-command mappings only for execution-related parsing."""
    normalized=normalize(text)
    mapping={normalize(k):normalize(v) for k,v in (confirmed_aliases or {}).items()}
    return mapping.get(normalized,normalized)

def predict_variant(text, confirmed_aliases=None):
    from turkai.core import guard, Prediction
    normalized=normalize(text)
    reason=guard(normalized)
    if reason: return Prediction('clarify',reason=reason,source='guard')
    return predict_rules(normalize_variant(normalized,confirmed_aliases))

def vocabulary_example(text):
    return ALIASES.get(normalize(text))
