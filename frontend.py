import streamlit as st

st.title("RAG Base ChatBot")

#Setup the session state variable to hold all the old messages.

if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display All historical massaages

for message in st.session_state.messages:
    st.chat_message(message['role']).markdown(message['content'])

prompt= st.chat_input("Peste your prompt here..")\

if prompt:
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({'role':'user', 'content': prompt})
    response = "Hii.. Akshay \nI am Jarvis \nHow can i help you"
    st.chat_message('assistant').markdown(response)
    st.session_state.messages.append({'role' : 'assistenct', 'content' : response})