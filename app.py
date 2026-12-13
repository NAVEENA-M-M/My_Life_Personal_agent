
import streamlit as st
import ollama

from database.db import (
    init_db,
    save_message,
    get_messages,
    clear_messages,
    save_memory,
    get_memories
)

# Page configuration
st.set_page_config(
    page_title="MyLife AI Agent",
    page_icon="🤖",
    layout="wide"
)

MODEL = "qwen3:1.7b"

# Initialize database
init_db()

# Load previous messages
if "messages" not in st.session_state:
    st.session_state.messages = get_messages()

# Sidebar
with st.sidebar:

    st.title("🤖 MyLife Menu")

    st.write("🏠 Home")
    st.write("📚 Study Assistant")
    st.write("📝 My Tasks")
    st.write("⚙️ Settings")

    st.divider()

    st.success("AI Model: Qwen3 1.7B")
    st.success("Chat History: Connected")
    st.success("Long-term Memory: Connected")

    # Save Memory Section
    st.divider()

    st.subheader("🧠 My Memory")

    memory_note = st.text_input(
        "What should MyLife remember?"
    )

    if st.button("Save Memory"):

        if memory_note.strip():

            save_memory("Personal", memory_note.strip())

            st.success("Memory saved successfully!")

        else:
            st.warning("Please enter something to remember.")

    # Clear Chat History
    st.divider()

    if st.button("Clear Chat History"):

        clear_messages()
        st.session_state.messages = []

        st.rerun()


# Main Dashboard
st.title("🤖 MyLife AI Agent")

st.caption("Your personal AI assistant")

st.subheader("Chat with MyLife")


# Display previous conversations
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User Input
prompt = st.chat_input("Ask MyLife anything...")


if prompt:

    # Save user message
    save_message("user", prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("MyLife is thinking..."):

            try:

                # Retrieve long-term memories
                memories = get_memories()

                memory_context = "\n".join(
                    [
                        f"{memory['category']}: {memory['content']}"
                        for memory in memories
                    ]
                )

                if not memory_context:
                    memory_context = "No saved memories yet."

                # Prepare system instructions
                system_message = (
                    "You are MyLife AI Agent, "
                    "a helpful personal assistant. "
                    "Use saved memories when relevant. "
                    "Do not invent personal facts.\n\n"
                    "Saved Memories:\n"
                    + memory_context
                )

                # Connect to Ollama
                response = ollama.chat(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": system_message
                        },
                        *st.session_state.messages
                    ]
                )

                answer = response.message.content

                st.markdown(answer)

                # Save assistant response
                save_message("assistant", answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error("Unable to connect to MyLife AI.")
                st.caption(str(e))



