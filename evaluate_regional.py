import json
from pathlib import Path
from turkai.regional import analyze

def main():
    rows=json.loads((Path(__file__).parent/'data/regional_challenge.json').read_text(encoding='utf-8'))
    for confirmed in (False,True):
        results=[analyze(row['text'],confirmed=confirmed) for row in rows]
        correct=sum(r.prediction.intent==row['intent'] for r,row in zip(results,rows))
        print({'condition':'confirmed dictionary' if confirmed else 'no confirmation','correct':correct,'n':len(rows),'accuracy':correct/len(rows)})
    print('Synthetic dictionary coverage check; not an independent regional benchmark.')
if __name__=='__main__': main()
