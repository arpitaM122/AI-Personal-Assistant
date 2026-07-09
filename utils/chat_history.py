import streamlit as st

def initialize_chat():
    """
    Initialize chat history.
    """

    if "messages" not in st.session_state:
        st.session_state.messages = []


def add_user_message(message):
    """
    Add user message.
    """

    st.session_state.messages.append(
        {
            "role": "user",
            "content": message
        }
    )


def add_assistant_message(message):
    """
    Add assistant message.
    """

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": message
        }
    )


def display_chat():

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])


def clear_chat():

    st.session_state.messages = []


def download_chat():

    conversation = ""

    for message in st.session_state.messages:

        conversation += (
            f"{message['role'].upper()}:\n"
            f"{message['content']}\n\n"
        )

    return conversation