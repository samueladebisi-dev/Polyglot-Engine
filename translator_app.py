import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import tempfile

# Page config
st.set_page_config(page_title="AI Translator", page_icon="🌍")

# Session state to store translated text
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

# Title
st.title("🌍 AI Language Translator")
st.markdown("### Translate any language instantly with AI")

# Input text
text = st.text_area("Enter text to translate")

# Language options
languages = {
    "English": "en",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Yoruba": "yo",
    "Igbo": "ig",
    "Hausa": "ha"
}

# Dropdowns
source_lang = st.selectbox("Source Language", list(languages.keys()))
target_lang = st.selectbox("Target Language", list(languages.keys()))

# Translate button
if st.button("Translate"):
    if text:
        try:
            translated = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.session_state.translated_text = translated

        except Exception as e:
            st.error("Translation failed. Try again.")
    else:
        st.warning("Please enter text")

# Display result
if st.session_state.translated_text:
    st.success("Translated Text:")
    st.code(st.session_state.translated_text, language="text")

    # Text-to-speech
    try:
        tts = gTTS(st.session_state.translated_text)
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        tts.save(temp_file.name)

        st.audio(temp_file.name)
    except:
        st.warning("Audio not available for this language")


st.button("Clear", on_click=lambda: st.session_state.update({"translated_text": ""}))