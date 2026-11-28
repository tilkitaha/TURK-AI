"""Consent-based response adaptation; never infer identity from names or location."""
from dataclasses import dataclass
from typing import Literal
from turkai.core import Prediction

@dataclass(frozen=True)
class LanguageProfile:
    consent: bool = False
    locale: str = 'tr-TR'
    region: str | None = None
    tone: Literal['neutral','formal','friendly'] = 'neutral'
    detail: Literal['brief','detailed'] = 'brief'
    def __post_init__(self):
        if type(self.consent) is not bool: raise ValueError('Consent must be boolean')
        if self.locale not in ('tr-TR','en-US','en-GB'): raise ValueError('Unsupported locale')
        if self.tone not in ('neutral','formal','friendly'): raise ValueError('Unsupported tone')
        if self.detail not in ('brief','detailed'): raise ValueError('Unsupported detail')
    def effective(self):
        return self if self.consent else LanguageProfile()
    def public_context(self):
        p=self.effective()
        return {'locale':p.locale,'tone':p.tone,'detail':p.detail}

def suggest_locale(region):
    """Optional suggestion only; must be confirmed by the user."""
    return {'TR':'tr-TR','US':'en-US','GB':'en-GB'}.get((region or '').upper())

def render(pred: Prediction, profile: LanguageProfile = LanguageProfile()):
    p=profile.effective()
    tr=p.locale=='tr-TR'
    labels={'wifi_on':('Wi-Fi açma','Enable Wi-Fi'),'wifi_off':('Wi-Fi kapatma','Disable Wi-Fi'),'volume_up':('Sesi artırma','Increase volume'),'volume_down':('Sesi azaltma','Decrease volume')}
    if pred.intent=='clarify':
        result=({'formal':'Lütfen isteğinizi daha açık ifade ediniz.','friendly':'Ne yapmak istediğini biraz daha açık söyler misin?','neutral':'Lütfen komutu netleştirin.'} if tr else {'formal':'Please clarify your request.','friendly':'Could you tell me a little more?','neutral':'Please clarify the command.'})[p.tone]
    elif pred.intent=='alarm_set':
        h,m=pred.slots['hour'],pred.slots['minute']
        time=f'{h:02d}:{m:02d}' if p.locale!='en-US' else f'{h%12 or 12}:{m:02d} {"AM" if h<12 else "PM"}'
        result=f'Algılanan komut: {time} için alarm kurma.' if tr else f'Detected command: set an alarm for {time}.'
    else:
        label=labels[pred.intent][0 if tr else 1]
        result=f'Algılanan komut: {label}.' if tr else f'Detected command: {label}.'
    if pred.intent!='clarify' and p.tone=='friendly': result=('Anladım! ' if tr else 'Got it! ')+result
    if pred.intent!='clarify' and p.tone=='formal': result=('Talebiniz analiz edildi. ' if tr else 'Your request has been analyzed. ')+result
    if p.detail=='detailed': result+=' '+('Bu bir simülasyondur; cihazda işlem yapılmadı.' if tr else 'This is a simulation; no device action was performed.')
    return result
