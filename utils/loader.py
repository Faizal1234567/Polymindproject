# utils/loader.py
import itertools, time
import streamlit as st
from threading import Event

def typing_loader(container, texts=("Thinking", "Working"), stop_event: Event = None):
    """
    Displays rotating loader text animation.
    stop_event → used to stop animation
    """
    frames = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]

    tcycle = itertools.cycle(texts)
    fcycle = itertools.cycle(frames)

    while True:
        if stop_event is not None and stop_event.is_set():
            break
        container.markdown(
            f"<div style='font-family:monospace'>{next(fcycle)} {next(tcycle)}…</div>",
            unsafe_allow_html=True,
        )
        time.sleep(0.25)
