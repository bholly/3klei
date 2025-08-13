import streamlit as st
from __version__ import __version__

def render_app(story_service, tts_service):
    
    st.title("Die 3 kleinen Eichhörnchen Geschichten Generator 🐿️🎙️📚")

    with st.sidebar:
        st.header("Einstellungen")
        world = st.text_area("Welt / Umgebung", "Kleines Dorf durch das ein Fluss fließt, umgeben von Wäldern. In der Mitte ein Dorfteich.")
        characters = st.text_input("Hauptcharaktere", "Die drei kleinen Eichhörnchen. Sie haben keine Namen, aber es sind zwei Brüder und eine Schwester. Ihr bester Freund ist der streunende Kater Kaspar. Weitere Charaktere: Ella, die Kuh; Willi der Wanderfalke; Erich, der Elch sowie andere Waldbewohner.")
        keywords = st.text_input("Schlagworte", "Fahrradausflug, Regenbogen, Schatz")
        tone = st.selectbox("Ton", ["freundlich", "lustig", "ruhig"], index=0)
        age = st.slider("Alter (max)", 4, 10, 6)
        length_words = st.slider("Länge (Wörter)", 300, 1000, 500)
        info = st.text_area("Info", "Die Geschichte soll immer mit folgendem Satz beginnen: 'Kennt ihr die drei kleinen Eichhörnchen? Sie wohnen bei Manuela auf dem Baum.'")

        with st.spinner("Azure Stimmen werden geladen..."):
            token = tts_service.get_token()
            voices = tts_service.list_voices(token)
            de_voices = [v for v in voices if v["Locale"].startswith("de")]
        voice = st.selectbox("Stimme", [f'{v["ShortName"]} ({v["Gender"]})' for v in de_voices])
        voice_short = voice.split(" ")[0]

    if st.button("Geschichte generieren und vorlesen"):
        with st.spinner("Generiere Geschichte..."):
            res = story_service.create_story(world, characters, keywords, tone, age, info, length_words)
            title = res.get("title", "Kein Titel")
            story = res.get("story", "")

        st.subheader(title)
        st.write(story)

        from utils import make_ssml_with_pauses
        with st.spinner("Azure TTS wird ausgeführt..."):
            ssml = make_ssml_with_pauses(voice_short, story)
            audio_bytes = tts_service.synthesize_ssml_to_mp3(ssml, token)

        st.audio(audio_bytes, format="audio/mpeg")
        st.download_button("MP3 herunterladen", data=audio_bytes, file_name="geschichte.mp3", mime="audio/mpeg")

    st.markdown(
    f"""
    <style>
    .footer {{
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        text-align: center;
        color: gray;
        font-size: 0.85em;
        padding: 5px 0;
        background-color: rgba(255, 255, 255, 0.8);  /* leicht transparent, optional */
        user-select: none;
        pointer-events: none;
    }}
    </style>

    <div class="footer">
        🐿️ Die 3 kleinen Eichhörnchen – {__version__}
    </div>
    """,
    unsafe_allow_html=True
    )
