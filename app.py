import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="Ayush AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
h1, h2, h3, h4 {
    color: white;
}
.footer {
    position: fixed;
    bottom: 10px;
    width: 100%;
    text-align: center;
    color: gray;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🤖 AI Chatbot")
st.caption("🚀 Built by Ayush Pandey")

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    
    model = st.selectbox(
        "Choose Model",
        ["tinyllama", "phi", "deepseek-r1:7b"]
    )

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []

    st.markdown("---")
    st.write("👨‍💻 Developer: Ayush Pandey")
    st.write("📌 Local AI Assistant")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input
prompt = st.chat_input("Ask me anything...")

if prompt:
    # User message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking... 🤔"):
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "stream": False
                }
            )

            result = response.json()
            answer = result["response"]

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Footer branding
st.markdown("""
<div class="footer">
    🤖 Chatbot by Ayush Pandey | Built with Streamlit + Ollama
</div>
""", unsafe_allow_html=True)