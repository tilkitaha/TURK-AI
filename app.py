import streamlit as st
from turkai.core import normalize,predict_rules
from turkai.ml import train,predict_ml
from turkai.llm import hybrid
from turkai.culture import LanguageProfile,render
from turkai.dialect import REGIONS,vocabulary_example
from turkai.regional import analyze,research_stratum,EXAMPLES
import json
from pathlib import Path

st.set_page_config(page_title='TÜRK-AI',layout='wide')
st.title('TÜRK-AI | Cultural Language Intelligence')
st.caption('Independent research prototype · No device actions · Synthetic research data')
@st.cache_resource
def model(): return train()
with st.sidebar:
    consent=st.checkbox('Use my preferences for this session')
    if consent:
        region=st.selectbox('Self-described language variety',['unknown',*REGIONS],format_func=lambda x:REGIONS.get(x,'Unknown / mixed'))
        locale=st.selectbox('Response locale',['tr-TR','en-US','en-GB'])
        tone=st.selectbox('Tone',['neutral','friendly','formal'])
        detail=st.selectbox('Detail',['brief','detailed'])
        profile=LanguageProfile(True,locale,region,tone,detail)
    else:
        region='unknown'; profile=LanguageProfile()
    st.caption('Region is self-reported, not inferred. Profile is not sent to the API.')
lab,bench,method=st.tabs(['Live laboratory','Coverage benchmark','Research methodology'])
with lab:
    example=st.selectbox('Example',['Custom','Saat 07:30 alarm kur',*EXAMPLES,'hele bi sesi kısma','25:90 alarm kur','nörüyon'])
    command=st.text_input('Turkish input',value='Saat 07:30 alarm kur' if example=='Custom' else example,key='cmd_'+example)
    preview=analyze(command,profile)
    if preview.proposed:
        st.info('Proposed standard form: '+preview.proposed)
        confirmed=st.checkbox('I confirm this preserves my meaning',key='confirm_'+command)
    else: confirmed=False
    result=analyze(command,profile,confirmed)
    cols=st.columns(2)
    with cols[0]:
        st.subheader('Semantic analysis')
        st.json(result.prediction.to_dict())
        st.write('Normalization:',result.normalized)
        st.write('Alias applied:',result.applied)
        gloss=vocabulary_example(command)
        if gloss: st.write('Illustrative vocabulary gloss:',gloss)
    with cols[1]:
        st.subheader('Personalized response')
        st.write(result.response)
        st.caption('Self-described stratum: '+research_stratum(region,consent))
        st.subheader('ML comparison')
        st.json(predict_ml(command,model()).to_dict())
    if st.button('Optional LLM analysis (sends command to API)'):
        pred=result.prediction if result.applied or result.prediction.source=='guard' else hybrid(command)
        st.json(pred.to_dict()); st.write(render(pred,profile))
with bench:
    rows=json.loads((Path(__file__).parent/'data/regional_challenge.json').read_text(encoding='utf-8'))
    comparison=[]
    for row in rows:
        a=analyze(row['text']); b=analyze(row['text'],confirmed=True)
        comparison.append({'text':row['text'],'expected':row['intent'],'without confirmation':a.prediction.intent,'with confirmation':b.prediction.intent})
    for col,label in zip(st.columns(2),['without confirmation','with confirmation']):
        score=sum(r[label]==r['expected'] for r in comparison)
        col.metric(label,f'{score}/{len(rows)}')
    st.dataframe(comparison)
    st.warning('Synthetic dictionary coverage check. Not an independent test of regional language accuracy.')
with method:
    st.markdown((Path(__file__).parent/'docs/TURKISH_DIALECTS.md').read_text(encoding='utf-8'))
    st.markdown((Path(__file__).parent/'docs/CULTURAL_ADAPTATION.md').read_text(encoding='utf-8'))
