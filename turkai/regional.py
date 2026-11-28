"""Conservative regional normalization with explicit provenance."""
from dataclasses import dataclass
from turkai.core import normalize,guard,predict_rules,Prediction
from turkai.dialect import REGIONS
from turkai.culture import LanguageProfile,render

# Shared colloquial forms, not evidence of geographic origin.
# Exact phrases are intentionally used to avoid changing negation or numbers.
EXAMPLES = {
    "sesi bi kıs": "sesi kıs",
    "sesi bi aç": "sesi aç",
    "hele bi sesi kıs": "sesi kıs",
    "hele bi sesi aç": "sesi aç",
    "wifi'yi bi aç": "wifi'yi aç",
    "wifi'yi bi kapat": "wifi'yi kapat",
}
@dataclass(frozen=True)
class RegionalResult:
    original: str
    normalized: str
    proposed: str | None
    applied: bool
    prediction: Prediction
    response: str

def analyze(text: str, profile: LanguageProfile=LanguageProfile(), confirmed: bool=False):
    normalized=normalize(text)
    proposal=EXAMPLES.get(normalized)
    blocked=guard(normalized)
    applied=bool(proposal and confirmed and not blocked)
    if blocked:
        pred=Prediction('clarify',reason=blocked,source='guard')
    else:
        pred=predict_rules(proposal if applied else normalized)
    return RegionalResult(text,normalized,proposal,applied,pred,render(pred,profile))

def research_stratum(selection: str, consent: bool):
    """Self-described variety, never inferred from utterance."""
    return selection if consent and selection in REGIONS else 'unknown'
