import streamlit as st
from langchain_community.chat_models import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Streamlit UI
st.set_page_config(page_title="Conversational AI Chatbot", layout="wide")
st.title("💬 Conversational AI Chatbot")

if not OPENAI_API_KEY:
    st.error("⚠️ Please set your OPENAI_API_KEY in a .env file")
else:
    # Initialize chatbot with memory
    llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, temperature=0)
    memory = ConversationBufferMemory()
    conversation = ConversationChain(llm=llm, memory=memory, verbose=False)

    # Chat UI
    if "chat_history" not in st.session_state:
        st.session_state["chat_history"] = []

    user_input = st.text_input("Ask me anything:")

    if user_input:
        response = conversation.run(user_input)
        st.session_state["chat_history"].append(("You", user_input))
        st.session_state["chat_history"].append(("Bot", response))

    # Display conversation history
    for speaker, text in st.session_state["chat_history"]:
        st.write(f"**{speaker}:** {text}")
