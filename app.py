import streamlit as st
from app.generator import generate_answer

# ---------------------- PAGE CONFIG ----------------------

st.set_page_config(
    page_title="Helpdesk AI Assistant",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ---------------------- CSS ----------------------

st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

.main .block-container{
    max-width:900px;
    padding-top:2rem;
    padding-bottom:1rem;
}

.stChatMessage{
    border-radius:15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------- SESSION ----------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------- SIDEBAR ----------------------


# ---------------------- HEADER ----------------------


st.markdown("""
<div style="text-align:center;">
    <h1>🤖 Helpdesk AI Assistant</h1>
    <p>Enterprise Helpdesk powered by Retrieval-Augmented Generation</p>
</div>
""", unsafe_allow_html=True)
# ---------------------- WELCOME ----------------------


if len(st.session_state.messages) == 0:


    st.markdown(
        "<h4 style='text-align:center;color:gray;'>How can I help you today?</h4>",
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("I forgot my password", use_container_width=True):
            st.session_state.example = "I forgot my password."
            st.rerun()

    with col2:
        if st.button("Check my leave balance", use_container_width=True):
            st.session_state.example = "How do I check my leave balance?"
            st.rerun()

    col3, col4 = st.columns(2)

    with col3:
        if st.button(" Salary / Payroll", use_container_width=True):
            st.session_state.example = "When will my salary be credited?"
            st.rerun()

    with col4:
        if st.button("My laptop is running slow", use_container_width=True):
            st.session_state.example = "My laptop is running slow."
            st.rerun()

    st.write("")

    st.markdown(
        "<p style='text-align:center;color:gray;'>or type your own question below 👇</p>",
        unsafe_allow_html=True
    )
# ---------------------- CHAT HISTORY ----------------------

# ---------------------- CHAT HISTORY ----------------------

for message in st.session_state.messages:

    if message["role"] == "user":

        left, right = st.columns([2, 5])

        with right:
            st.markdown(
                f"""
                <div style="
                background:#2563EB;
                color:white;
                padding:15px;
                border-radius:18px;
                margin:8px 0;
                text-align:left;
                ">
                {message["content"]}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        left, right = st.columns([5, 2])

        with left:
            st.markdown(
                f"""
                <div style="
                background:#F3F4F6;
                color:#111827;
                padding:15px;
                border-radius:18px;
                margin:8px 0;
                border:1px solid #E5E7EB;
                ">
                {message["content"]}
                </div>
                """,
                unsafe_allow_html=True
            )

# ---------------------- CHAT INPUT ----------------------

prompt = st.chat_input("💬 Ask your question...")

if "example" in st.session_state:
    prompt = st.session_state.pop("example")

# ---------------------- CHAT ----------------------

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    st.rerun()

# ---------------------- ASSISTANT ----------------------
# ---------------------- ASSISTANT ----------------------

if (
    len(st.session_state.messages) > 0
    and st.session_state.messages[-1]["role"] == "user"
):

    question = st.session_state.messages[-1]["content"]

    with st.spinner("Searching knowledge base..."):

        result = generate_answer(question)

        answer = result["generated_answer"]

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )

    st.rerun()