import streamlit as st
import threading

from db import add_message, load_messages, auto_title
from ai_router import (
    route_models,
    call_model,
    ensemble,
    bloom_level,
    build_context,
    stream_model
)
from exporters import export_pdf, export_doc
from utils.loader import typing_loader
from config import MODELS


def chat_page(ss):  # 🔴 CHANGED: removed cookies parameter
    from ui.topbar import topbar_ui
    from ui.sidebar import sidebar_ui

    topbar_ui(ss)
    sidebar_ui(ss)  # 🔴 CHANGED: removed cookies argument

    if ss.current_chat is None:
        st.info("Create or select a conversation from the left sidebar to begin.")
        return

    msgs = load_messages(ss.current_chat)

    # -------------------------------------
    # Display History
    # -------------------------------------
    st.markdown('<div class="chat-wrap">', unsafe_allow_html=True)
    for role, msg, ts in msgs:
        st.chat_message("user" if role == "user" else "assistant").write(msg)
    st.markdown('</div>', unsafe_allow_html=True)

    # -------------------------------------
    # User input
    # -------------------------------------
    user_input = st.chat_input("Type your message…")
    if not user_input:
        return

    add_message(ss.current_chat, "user", user_input)
    if len(msgs) == 0:
        auto_title(ss.current_chat)

    lvl = bloom_level(user_input)

    # -------------------------------------
    # Route / pick models
    # -------------------------------------
    manual_override = False

    if ss.force_tongyi_once:
        picked = [MODELS["tongyi"], MODELS["deepseek"]]
        reason = "Deep Research → Tongyi + DeepSeek"
        ss.force_tongyi_once = False
        manual_override = True

    elif ss.manual_model != "Auto":
        picked = [MODELS[ss.manual_model]]
        reason = f"Manual → {ss.manual_model}"
        manual_override = True

    else:
        picked, reason = route_models(user_input)

    st.caption(f"Routing → {reason} | Bloom → **{lvl}**")

    convo_ctx = load_messages(ss.current_chat)
    msgs_for_call = build_context(ss.system_prompt, convo_ctx, user_input)

    # -------------------------------------------------------
    # MANUAL STREAMING
    # -------------------------------------------------------
    if manual_override:
        placeholder = st.chat_message("assistant")
        stream_area = placeholder.empty()

        loader_box = st.empty()
        ss.stop_loader = False
        t = threading.Thread(
            target=typing_loader,
            args=(loader_box, ("Thinking", "Working")),
            daemon=True,
        )
        t.start()

        buf = ""
        for chunk in stream_model(picked[0], msgs_for_call):
            if chunk is None:
                break
            buf += chunk
            stream_area.write(buf)

        ss.stop_loader = True
        loader_box.empty()

        final_text = buf.strip() or "(no content)"
        add_message(ss.current_chat, "assistant", final_text)
        return

    # -------------------------------------------------------
    # AUTO MULTI-MODEL
    # -------------------------------------------------------
    results = []
    threads = []

    loader_box = st.empty()
    ss.stop_loader = False
    t = threading.Thread(
        target=typing_loader,
        args=(loader_box, ("Thinking", "Working")),
        daemon=True,
    )
    t.start()

    def worker(model):
        results.append(call_model(model, msgs_for_call))

    for m in picked:
        th = threading.Thread(target=worker, args=(m,))
        th.start()
        threads.append(th)

    for th in threads:
        th.join()

    ss.stop_loader = True
    loader_box.empty()

    # --- Raw model outputs ---
    with st.expander("📊 Individual Model Outputs", expanded=False):
        for r in results:
            st.markdown(f"### {r['model']}")
            st.write(r["text"])
            st.markdown("---")

    # --- Ensemble ---
    final = ensemble(results, lvl)
    st.chat_message("assistant").write(final)
    add_message(ss.current_chat, "assistant", final)

    # --- TL;DR ---
    with st.expander("⚡ Optional: Show TL;DR summary", expanded=False):
        if st.button("Generate TL;DR now", use_container_width=True):
            smsg = [
                {"role": "system", "content": "Provide 3–6 bullet summary."},
                {"role": "user", "content": final},
            ]
            sum_resp = call_model(MODELS["minimax"], smsg)
            if sum_resp["text"]:
                st.chat_message("assistant").write("**TL;DR**\n\n" + sum_resp["text"])
                add_message(ss.current_chat, "assistant", "**TL;DR**\n\n" + sum_resp["text"])

    # --- Export ---
    col1, col2 = st.columns([1, 1])
    with col1:
        pdf = export_pdf(ss.current_chat, "conversation.pdf")
        with open(pdf, "rb") as f:
            st.download_button(
                "📄 Download PDF", f, file_name="conversation.pdf", use_container_width=True
            )
    with col2:
        doc = export_doc(ss.current_chat, "conversation.docx")
        with open(doc, "rb") as f:
            st.download_button(
                "📝 Download DOCX", f, file_name="conversation.docx", use_container_width=True
            )
