import os
import streamlit as st

# ✅ Local imports
from ui.login import login_screen
from ui.chat_area import chat_page
from db import init_db

# ============================================================
# ✅ MUST BE FIRST
# ============================================================
st.set_page_config(page_title="🧠 Polymind", layout="wide")

# ============================================================
# ✅ DATABASE INIT
# ============================================================
init_db()

# ============================================================
# ✅ SESSION STATE INITIALIZATION
# ============================================================
ss = st.session_state

ss.setdefault("user_id", None)
ss.setdefault("user_email", None)
ss.setdefault("current_chat", None)
ss.setdefault("manual_model", "Auto")
ss.setdefault("system_prompt_visible", False)
ss.setdefault(
    "system_prompt",
    "You are a helpful assistant. Provide structured and concise answers."
)
ss.setdefault("force_tongyi_once", False)
ss.setdefault("stop_loader", True)
ss.setdefault("logged_in", False)

# ============================================================
# ✅ MAIN APP LOGIC
# ============================================================
def main():
    if not ss.logged_in or ss.user_id is None:
        # ✅ User NOT logged in
        login_screen(ss)
    else:
        # ✅ User logged in → load Chat UI
        chat_page(ss)

# ============================================================
# ✅ ENTRY POINT
# ============================================================
if __name__ == "__main__":
    main()
