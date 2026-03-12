import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")
API_KEY = os.getenv("API_KEY")

st.title("Chat MVP")

# guardar histórico
if "messages" not in st.session_state:
    st.session_state.messages = []

# mostrar histórico
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# input do usuário
if prompt := st.chat_input("Digite sua mensagem"):
    if not API_URL:
        st.error("Defina a variável de ambiente API_URL para enviar mensagens.")
        st.stop()

    if not API_KEY:
        st.error("Defina a variável de ambiente API_KEY para autenticar a requisição.")
        st.stop()

    # mostrar mensagem do usuário
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    # chamar sua API
    headers = {"Authorization": f"Bearer {API_KEY}"}

    try:
        response = requests.post(
            API_URL + "/chat",
            json={"message": prompt},
            headers=headers,
            timeout=30,
        )
        response.raise_for_status()
        data = response.json()
        bot_response = data.get("response", "Resposta não encontrada no retorno da API.")
    except requests.RequestException as exc:
        bot_response = f"Erro ao chamar API: {exc}"

    # salvar resposta
    st.session_state.messages.append({"role": "assistant", "content": bot_response})

    with st.chat_message("assistant"):
        st.write(bot_response)