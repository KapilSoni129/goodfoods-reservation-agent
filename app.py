# app.py
import streamlit as st
from agent import process_user_message

st.set_page_config(page_title="GoodFoods Reservation Bot", layout="wide")
st.title("🧑‍🍳 GoodFoods Restaurant Reservation Assistant")

if "history" not in st.session_state:
    st.session_state.history = []

def display_messages():
    for msg in st.session_state.history:
        role = msg["role"]
        content = msg["content"]
        with st.chat_message(role):
            st.markdown(content)

def add_message(role, content):
    st.session_state.history.append({"role": role, "content": content})

# Display conversation history
display_messages()

# Get user input
if user_input := st.chat_input("How can I help you with your reservation?"):
    # Display user message immediately
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Process via agent (don't add to history yet, agent will handle it)
    assistant_response = process_user_message(user_input, st.session_state.history)
    
    # Now add both messages to history
    add_message("user", user_input)
    add_message("assistant", assistant_response)
    
    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
