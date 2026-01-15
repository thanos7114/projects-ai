"""
Simple local LLM chat app using Streamlit and Ollama.

Requirements:
- Ollama installed locally (https://ollama.com)
- A small model pulled locally, e.g.: `ollama pull deepseek-r1`

This app:
- Uses a local Ollama model (no paid APIs).
- Provides a text input for user prompts.
- Displays model responses.
- Keeps chat history in the current browser session.
"""

import streamlit as st
import ollama


# --- Basic page configuration ---
# These settings control the tab title and layout of the Streamlit app.
st.set_page_config(page_title="Local LLM Chat (Ollama + Streamlit)", layout="wide")


# --- Constants ---
# Name of the local Ollama model to use.
# Make sure you have pulled this model locally via:
#   ollama pull deepseek-r1
MODEL_NAME = "deepseek-r1"


def init_session_state() -> None:
    """
    Initialize Streamlit session state variables used by the app.

    - messages: list of dicts representing the chat history.
      Each message has:
        { "role": "user" | "assistant", "content": "<text>" }
    """
    if "messages" not in st.session_state:
        # Start the conversation with a simple assistant greeting.
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hi! I'm a local LLM running via Ollama. How can I help you today?",
            }
        ]


def call_ollama_chat(messages: list[dict]) -> str:
    """
    Call the local Ollama model with the full chat history and return the assistant reply.

    Parameters
    ----------
    messages : list[dict]
        The full chat history in the format expected by Ollama:
        [{"role": "user" | "assistant", "content": "<text>"}]

    Returns
    -------
    str
        The assistant's reply text.
    """
    # We use the non-streaming API for simplicity.
    # If you want streaming responses, you can set `stream=True`
    # and iterate over the chunks.
    response = ollama.chat(
        model=MODEL_NAME,
        messages=messages,
    )
    # The full response is a dict; the assistant's text is under "message" -> "content".
    return response["message"]["content"]


def render_chat_history() -> None:
    """
    Render the existing chat history stored in session_state.messages.

    This uses Streamlit's chat-style containers to visually separate user
    and assistant messages.
    """
    for msg in st.session_state.messages:
        # st.chat_message picks a style based on the role ("user" or "assistant").
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])


def main() -> None:
    """Main entry point for the Streamlit app."""
    init_session_state()

    st.title("Local LLM Chat")
    st.caption(
        "Powered by Ollama and a local model (`deepseek-r1`). "
        "All processing happens on your machine."
    )

    # Display the existing conversation.
    render_chat_history()

    # --- Input area ---
    # st.chat_input automatically appears at the bottom of the page
    # and is optimized for chat-style apps.
    user_prompt = st.chat_input("Type your message and press Enter...")

    # If the user entered something, handle it.
    if user_prompt:
        # 1. Append the user's message to the history.
        st.session_state.messages.append({"role": "user", "content": user_prompt})

        # 2. Show the new user message immediately in the UI.
        with st.chat_message("user"):
            st.markdown(user_prompt)

        # 3. Call the local Ollama model and show a placeholder while it thinks.
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    assistant_reply = call_ollama_chat(st.session_state.messages)
                except Exception as e:
                    # If something goes wrong (e.g., Ollama not running),
                    # display a helpful error instead of crashing.
                    assistant_reply = (
                        "There was an error calling the local Ollama model.\n\n"
                        f"Details: `{e}`\n\n"
                        "Please check that:\n"
                        "- Ollama is installed and running (`ollama serve`).\n"
                        f"- The model `{MODEL_NAME}` has been pulled (`ollama pull {MODEL_NAME}`)."
                    )

                # Display the assistant's reply text.
                st.markdown(assistant_reply)

        # 4. Save the assistant reply to the chat history so it persists.
        st.session_state.messages.append(
            {"role": "assistant", "content": assistant_reply}
        )


if __name__ == "__main__":
    # Running `streamlit run app.py` will start this app.
    main()

