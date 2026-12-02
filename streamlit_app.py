from pathlib import Path

import streamlit as st


st.set_page_config(page_title="Decimal Draft", layout="wide")

st.html("""
    <style>
      [data-testid="stHeader"] { display: none; }
      [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
    </style>
""")

game_file = Path(__file__).with_name("index.html")

if hasattr(st, "iframe"):
    st.iframe(game_file, height="content")
else:
    # Keep the game usable on older Streamlit installations.
    from streamlit.components.v1 import html

    html(game_file.read_text(encoding="utf-8"), height=1000, scrolling=True)
