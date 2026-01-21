from ollama import chat
from ollama import ChatResponse
import streamlit as st
from time import sleep

if "messagens" not in st.session_state:
    st.session_state.messagens = []

def resposta(prompt):
    response: ChatResponse = chat(model="qwen3:0.6b", messages=[
        {
            'role':'user',
            'content': 'me conte uma piada',
        },
    ])
    
    for char in response['message']['content']:
        yield char
        sleep(0.003)
    
st.title("Meu ollama chat")


    
for msg in st.session_state.messagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Digite algo para a IA"):
    st.session_state.messagens.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
        
    with st.chat_message("assistant"):
        response = st.write(resposta(prompt))

    st.session_state.messagens.append({"role": "assistant", "content": response})