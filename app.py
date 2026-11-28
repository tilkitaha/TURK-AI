import streamlit as st
from turkai.core import predict_rules
from turkai.ml import train,predict_ml
from turkai.llm import hybrid
st.title('TURK-AI | Turkish command laboratory')
@st.cache_resource
def model(): return train()
text=st.text_input('Turkish command','Saat 07:30 alarm kur')
if st.button('Analyze'):
    st.json(predict_rules(text).to_dict()); st.json(predict_ml(text,model()).to_dict())
if st.button('Run optional hybrid (may send text to API)'):
    st.json(hybrid(text).to_dict())
st.caption('Independent research prototype; no device actions.')
