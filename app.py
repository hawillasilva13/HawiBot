import streamlit as st
from hawibot import responder

st.set_page_config(page_title="HawiBot", page_icon="🩺", layout="centered")

st.title("HawiBot")
st.caption("Recepcionista virtual inteligente")

# Inicializa o histórico
if "historico" not in st.session_state:
    st.session_state.historico = [
        {"role": "assistant", "content": "Olá! Sou o HawiBot. Como posso ajudar?"}
    ]

if "estado" not in st.session_state:
    st.session_state.estado = False

# Menu lateral
with st.sidebar:
    st.header("HawiBot")
    st.caption("Projeto demonstrativo de inteligência artificial")

    if st.button("Nova conversa"):
        st.session_state.historico = []
        st.session_state.estado = False

    st.info("Não informe dados pessoais ou médicos reais.")

# Exibe as mensagens anteriores
for item in st.session_state.historico:
    with st.chat_message(item["role"]):
        st.write(item["content"])

# Recebe uma nova mensagem
mensagem = st.chat_input("Digite sua mensagem...")

if mensagem:
    st.session_state.historico.append({"role": "user", "content": mensagem})

    with st.chat_message("user"):
        st.write(mensagem)

    resposta, estado = responder(mensagem, st.session_state.estado)

    st.session_state.estado = estado

    st.session_state.historico.append({"role": "assistant", "content": resposta})

    with st.chat_message("assistant"):
        st.write(resposta)
