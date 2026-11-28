"""Optional pretrained ByT5 fine-tuning experiment; not used by the public demo."""
import argparse
import json
import random
from pathlib import Path
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--model',default='google/byt5-small')
    parser.add_argument('--epochs',type=int,default=2)
    parser.add_argument('--batch-size',type=int,default=4)
    parser.add_argument('--output',default='artifacts/byt5')
    args=parser.parse_args()
    random.seed(42); torch.manual_seed(42)
    root=Path(__file__).resolve().parents[1]
    rows=json.loads((root/'data/parallel_v4.json').read_text(encoding='utf-8'))
    train=[r for r in rows if r['split']=='train']
    dev=[r for r in rows if r['split']=='dev']
    test=[r for r in rows if r['split']=='test']
    tokenizer=AutoTokenizer.from_pretrained(args.model)
    device='cuda' if torch.cuda.is_available() else 'cpu'
    model=AutoModelForSeq2SeqLM.from_pretrained(args.model).to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=5e-5)
    def batches(rs):
        for i in range(0,len(rs),args.batch_size): yield rs[i:i+args.batch_size]
    def evaluate(rs):
        model.eval(); results=[]
        with torch.no_grad():
            for batch in batches(rs):
                inputs=tokenizer(['standard Turkish: '+r['input'] for r in batch],padding=True,truncation=True,max_length=256,return_tensors='pt').to(device)
                output=model.generate(**inputs,max_new_tokens=256,num_beams=2)
                results.extend(tokenizer.batch_decode(output,skip_special_tokens=True))
        return {'n':len(rs),'exact_match':sum(a==r['target'] for a,r in zip(results,rs))/len(rs),'errors':[{'input':r['input'],'target':r['target'],'actual':a} for a,r in zip(results,rs) if a!=r['target']]}
    best=-1; dest=Path(args.output);dest.mkdir(parents=True,exist_ok=True)
    for epoch in range(args.epochs):
        random.shuffle(train);model.train()
        for batch in batches(train):
            inputs=tokenizer(['standard Turkish: '+r['input'] for r in batch],padding=True,truncation=True,max_length=256,return_tensors='pt').to(device)
            labels=tokenizer([r['target'] for r in batch],padding=True,truncation=True,max_length=256,return_tensors='pt').input_ids.to(device)
            labels[labels==tokenizer.pad_token_id]=-100
            opt.zero_grad();loss=model(**inputs,labels=labels).loss;loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),1.0);opt.step()
        result=evaluate(dev);print('epoch',epoch+1,'dev exact',result['exact_match'])
        if result['exact_match']>best:
            best=result['exact_match'];model.save_pretrained(dest);tokenizer.save_pretrained(dest)
    model=AutoModelForSeq2SeqLM.from_pretrained(dest).to(device)
    report=evaluate(test);(dest/'synthetic_test_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Synthetic test exact match:',report['exact_match'])
if __name__=='__main__':main()
