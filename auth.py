import os
import streamlit as st

def authenticate():
    st.set_page_config(
        page_title="3 kleine Eichhörnchen",
        page_icon="🐿️",  # Emoji oder Pfad zu einer .png/.ico-Datei
        layout="centered"  # optional: "wide" oder "centered"
    )
    access_code = os.environ.get("ACCESS_CODE")
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.authenticated:
        st.subheader("🔒 Willkommen bei den 3 kleinen Eichhörnchen!")
        user_code = st.text_input("Bitte verrate mir, wo die 3 Eichhörnchen wohnen:", type="password")
        
        if st.button("Los geht's!"):
            if user_code == access_code:
                st.session_state.authenticated = True
                st.success("Magisches Wort akzeptiert – Willkommen! 🌟")
                st.rerun()
            else:
                st.error("Das war nicht das richtige magische Wort 🪄")
        st.stop()
