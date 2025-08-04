import streamlit as st
from app import generate_prab_response

st.title('P.R.A.B.')
st.caption('Predictive Referral Analysis for Brain & Spine')
referral_text = st.text_area('Paste referral here:')
if st.button('Generate response'):
    if referral_text.strip():
        response = generate_prab_response(referral_text)
        st.text_area('Generated Response:', response, height=300)
        st.download_button('Copy/Download Response', response, file_name='prab_output.txt')
st.markdown('---')
st.markdown('Designed by Mr Malhotra')
