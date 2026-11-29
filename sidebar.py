import streamlit as st
from db import (
    list_conversations,
    create_conversation,
    rename_conversation,
    delete_conversation,
)
from exporters import export_pdf, export_doc


def sidebar_ui(ss):  # 🔴 CHANGED: removed cookies parameter
    with st.sidebar:
        st.subheader("💬 Conversations")

        # ➕ New Chat
        c1, c2 = st.columns([1, 1])
        with c1:
            if st.button("➕ New Chat", use_container_width=True):
                cid = create_conversation(ss.user_id, "New chat")
                ss.current_chat = cid
                ss.manual_model = "Auto"  # reset model select
                st.rerun()

        # Export (PDF + DOCX)
        with c2:
            disabled = ss.current_chat is None
            if st.button("⬇ Export", disabled=disabled, use_container_width=True):
                if ss.current_chat:
                    pdf = export_pdf(ss.current_chat, "conversation.pdf")
                    doc = export_doc(ss.current_chat, "conversation.docx")

                    with open(pdf, "rb") as f:
                        st.download_button(
                            "📄 PDF",
                            f,
                            file_name="conversation.pdf",
                            use_container_width=True,
                        )
                    with open(doc, "rb") as f:
                        st.download_button(
                            "📝 DOCX",
                            f,
                            file_name="conversation.docx",
                            use_container_width=True,
                        )

        st.markdown("---")

        # Conversations list
        for cid, title, created in list_conversations(ss.user_id):
            label = ("⭐ " if ss.current_chat == cid else "💭 ") + (title or "Untitled")

            if st.button(label, key=f"sel_{cid}", use_container_width=True):
                ss.current_chat = cid
                st.rerun()

            with st.popover("⚙"):
                new_title = st.text_input(
                    "Rename",
                    value=title,
                    key=f"rename_{cid}",
                )
                if st.button("✅ Save", key=f"save_{cid}", use_container_width=True):
                    rename_conversation(cid, new_title.strip() or "Untitled")
                    st.rerun()

                st.markdown("---")

                if st.button("🗑 Delete", key=f"del_{cid}", use_container_width=True):
                    if ss.current_chat == cid:
                        ss.current_chat = None
                    delete_conversation(cid)
                    st.rerun()

        st.markdown("---")

        # Account section
        st.subheader("👤 Account")

        if ss.user_email:
            st.success(f"Logged in as {ss.user_email}")

        if st.button("Logout", use_container_width=True):
            ss.user_id = None
            ss.user_email = None
            ss.current_chat = None
            ss.logged_in = False   # ✅ SESSION LOGOUT
            st.rerun()
