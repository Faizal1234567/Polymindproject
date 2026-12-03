# ui/topbar.py
import streamlit as st
from db import create_conversation
from config import MODELS

def topbar_ui(ss):
    st.markdown("---")

    left, mid, right = st.columns([0.5, 0.3, 0.2])

    # -----------------------
    # Title
    # -----------------------
    with left:
        st.markdown("### 🧠 Polymind — Multi-Model AI")

    # -----------------------
    # Manual model selection
    # -----------------------
    with mid:
        model_list = ["Auto"] + list(MODELS.keys())
        idx = model_list.index(ss.manual_model) if ss.manual_model in model_list else 0
        ss.manual_model = st.selectbox(
            "Model",
            model_list,
            index=idx,
            help="Auto = routing"
        )

    # -----------------------
    # New chat
    # -----------------------
    with right:
        if st.button("✨ New Chat", use_container_width=True):
            cid = create_conversation(ss.user_id, "New chat")
            ss.current_chat = cid
            ss.manual_model = "Auto"
            st.rerun()

    # -----------------------
    # Optional system prompt
    # -----------------------
    ss.system_prompt_visible = st.checkbox("System prompt", value=ss.system_prompt_visible)
    if ss.system_prompt_visible:
        ss.system_prompt = st.text_area("Prompt", value=ss.system_prompt, height=100)
