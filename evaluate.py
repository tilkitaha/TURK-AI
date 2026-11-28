import json
from pathlib import Path
from sklearn.metrics import accuracy_score, f1_score
from turkai.core import predict_rules
from turkai.ml import train, predict_ml
def main():
    rows=json.loads((Path(__file__).parent/'data/test.json').read_text())
    model=train()
    for name,fn in [('rules',predict_rules),('ml',lambda t:predict_ml(t,model))]:
        results=[fn(r['text']) for r in rows]; truth=[r['intent'] for r in rows]; pred=[p.intent for p in results]
        print(name, {'n':len(rows),'accuracy':round(accuracy_score(truth,pred),3),'macro_f1':round(f1_score(truth,pred,average='macro'),3),'exact_match':round(sum(p.intent==r['intent'] and p.slots==r['slots'] for p,r in zip(results,rows))/len(rows),3)})
if __name__=='__main__': main()
