import streamlit as st
from turkai.core import predict_rules
from turkai.ml import train,predict_ml
from turkai.llm import hybrid
from turkai.culture import LanguageProfile,render,suggest_locale

st.title('TÜRK-AI | Turkish language laboratory')
st.caption('Independent research prototype. No device actions.')
@st.cache_resource
def model(): return train()

with st.sidebar:
    st.header('Language preferences')
    consent=st.checkbox('Use my language preferences for this session')
    if consent:
        region=st.selectbox('Optional broad region',['Not specified','TR','US','GB','PL'])
        suggestion=suggest_locale(region)
        if suggestion: st.caption('Suggested locale: '+suggestion+' — choose below to confirm.')
        locale=st.selectbox('Response locale',['tr-TR','en-US','en-GB'])
        tone=st.selectbox('Preferred tone',['neutral','friendly','formal'])
        detail=st.selectbox('Response length',['brief','detailed'])
        profile=LanguageProfile(True,locale,None if region=='Not specified' else region,tone,detail)
    else: profile=LanguageProfile()
    st.caption('No profile is stored permanently or sent to the model provider.')

text=st.text_input('Turkish command','Saat 07:30 alarm kur')
if st.button('Analyze offline'):
    prediction=predict_rules(text)
    st.subheader('Rule-based result'); st.json(prediction.to_dict())
    st.subheader('Personalized response'); st.write(render(prediction,profile))
    st.subheader('ML baseline'); st.json(predict_ml(text,model()).to_dict())
if st.button('Run optional hybrid (may send command text to API)'):
    prediction=hybrid(text)
    st.json(prediction.to_dict()); st.write(render(prediction,profile))
