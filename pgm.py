import streamlit as st
import ollama

# Page configuration (must be first Streamlit call)
st.set_page_config(
    page_title="Mini ChatGPT",
    page_icon="🤖",
)

# App title
st.title("Mini ChatGPT")
st.caption("Powered by Ollama (Gemma 2B)")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Show user message
    with st.chat_message("user"):
        st.write(user_input)

    try:
        # Send messages to Ollama
        response = ollama.chat(
            model="gemma:2b",
            messages=st.session_state.messages
        )

        assistant_reply = response["message"]["content"]

        # Store assistant reply
        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_reply
        })

        # Show assistant reply
        with st.chat_message("assistant"):
            st.write(assistant_reply)

    except Exception:
        st.error("Ollama is not running or the model is not available.")

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
