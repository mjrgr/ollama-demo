import streamlit as st
from llama_index.llms.ollama import Ollama
from llama_index.core.llms import ChatMessage

# Function to get chatbot response from Ollama API
def get_ollama_response(user_input):
    llm = Ollama(base_url='http://ollama:11434', model="trail-running-model", request_timeout=60.0)
    return llm.complete(user_input).text

# Streamlit interface
st.title("Chatbot with TrailRunning Ollama")
st.write("Ask me anything!")
messages = st.container(height=640, width=1024)
if prompt := st.chat_input("Say something"):
    messages.chat_message("user").write(prompt)
    response = get_ollama_response(prompt)
    messages.chat_message("assistant").write(f"{response}")