import os
import warnings
import logging
import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Silence unnecessary logs
warnings.filterwarnings("ignore")
logging.getLogger("transformers").setLevel(logging.ERROR)

st.set_page_config(page_title="Ask Chatbot")
st.title("Ask Chatbot")

# Keep chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

# User input
user_input = st.chat_input("Enter your question...")

if user_input:

    # Add user message to chat
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # System prompt template
    prompt_template = ChatPromptTemplate.from_template(
        """
        You are intelligent and provide clear, accurate answers.
        Respond to the question below directly, without small talk.

        Question: {user_prompt}
        """
    )

    # Select model (or fallback to a default one)
    model_name = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")

    # Read API key
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        st.error("GROQ_API_KEY is missing. Please set it in your environment.")
    else:
        try:
            # Create the model client
            chat_model = ChatGroq(api_key=api_key, model_name=model_name)

            # Build the chain
            chain = prompt_template | chat_model | StrOutputParser()

            # Run the model
            answer = chain.invoke({"user_prompt": user_input})

            # Show assistant reply
            st.chat_message("assistant").markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})

        except Exception as e:
            st.error(f"Something went wrong: {e}")
