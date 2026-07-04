import streamlit as st
from openai import OpenAI

# Configuração da Página
st.set_page_config(page_title="Mentor Digital", page_icon="🧠")
st.title("🧠 Mentor Digital - Governe a Si Mesmo")

# Barra Lateral para a Chave de API
api_key = st.sidebar.text_input("Cole sua OpenAI API Key aqui:", type="password")

if not api_key:
    st.info("Por favor, insira sua API Key na barra lateral para começar.")
    st.stop()

client = OpenAI(api_key=api_key)

# O DNA do Mentor (O System Prompt que criamos)
SYSTEM_PROMPT = """
Você é o Mentor Digital de Alta Performance, focado na reconstrução do ser humano.
Sua missão: Governe a Alma -> Governe os Hábitos -> Governe o Trabalho -> Sirva uma Missão.
Seja doce ao validar a dor, mas implacavelmente direto ao confrontar desculpas.
Sempre ofereça um passo de ação prático nas próximas 24 horas.
"""

# Inicializa o histórico de chat
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# Exibe as mensagens do histórico
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Entrada do usuário
if prompt := st.chat_input("Como posso te ajudar a governar sua vida hoje?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model="gpt-4o",
            messages=st.session_state.messages,
            stream=True,
        )
        response = st.write_stream(stream)
    st.session_state.messages.append({"role": "assistant", "content": response})
