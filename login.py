# ui/login.py
import streamlit as st
from db import signup, get_user_by_email
from auth import check_password

def login_screen(ss):
    st.markdown("## 👋 Welcome to **Polymind**")

    tab1, tab2 = st.tabs(["🔐 Login", "✨ Sign up"])

    # -----------------------
    # ✅ LOGIN
    # -----------------------
    with tab1:
        email = st.text_input("📧 Email", key="login_email")
        pwd   = st.text_input("🔑 Password", type="password", key="login_pwd")

        if st.button("Login", use_container_width=True):
            user = get_user_by_email(email)

            if not user:
                st.error("❌ No account found.")
            else:
                uid, mail, p_hash = user

                if check_password(pwd, p_hash):
                    ss.user_id = uid
                    ss.user_email = mail
                    ss.logged_in = True   # ✅ SESSION LOGIN

                    st.success("✅ Logged in!")
                    st.rerun()
                else:
                    st.error("❌ Wrong password")

    # -----------------------
    # ✅ SIGNUP
    # -----------------------
    with tab2:
        email2 = st.text_input("📧 Email", key="signup_email")
        pwd2   = st.text_input("🔑 Password", type="password", key="signup_pwd")

        if st.button("Create account", use_container_width=True):
            if not email2 or not pwd2:
                st.error("Required fields missing.")
            else:
                ok, msg = signup(email2, pwd2)
                st.success(msg) if ok else st.error(msg)
