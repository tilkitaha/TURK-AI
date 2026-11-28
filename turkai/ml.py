"""Supervised baseline: character TF-IDF + logistic regression."""
import json
from pathlib import Path
from turkai.core import normalize, Prediction, guard, predict_rules

def train(path=None):
    from sklearn.pipeline import make_pipeline
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    rows=json.loads(Path(path or Path(__file__).resolve().parents[1]/'data/train.json').read_text())
    model=make_pipeline(TfidfVectorizer(analyzer='char',ngram_range=(2,4),lowercase=False),LogisticRegression(max_iter=1000,random_state=42))
    return model.fit([normalize(r['text']) for r in rows],[r['intent'] for r in rows])

def predict_ml(text, model, threshold=.50):
    normalized=normalize(text)
    if guard(normalized): return Prediction('clarify',reason='Guard rejected input',source='guard')
    probabilities=model.predict_proba([normalized])[0]
    i=probabilities.argmax(); intent=model.classes_[i]; score=float(probabilities[i])
    if score<threshold: return Prediction('clarify',reason=f'Low model score {score:.3f}',source='ml')
    if intent=='alarm_set':
        rule=predict_rules(text)
        if rule.intent!='alarm_set': return Prediction('clarify',reason='No validated alarm slots',source='ml')
        return Prediction(intent,rule.slots,f'Model score {score:.3f}',source='ml')
    return Prediction(intent,reason=f'Model score {score:.3f}',source='ml')
