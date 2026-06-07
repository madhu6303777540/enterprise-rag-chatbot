
import streamlit as st
import requests
st.title("Enterprise RAG Assistant")
q=st.text_input("Question")
if st.button("Ask"):
    r=requests.post("http://localhost:8000/ask",json={"question":q})
    st.write(r.json())
