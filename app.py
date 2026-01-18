import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text between multiple languages using Deep Translator.")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko"
}

text = st.text_area(
    "Enter text to translate",
    height=150,
    placeholder="Type your text here..."
)

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source Language", languages.keys())
with col2:
    target_lang = st.selectbox("Target Language", languages.keys())

enable_tts = st.checkbox("🔊 Enable Text-to-Speech")

if st.button("Translate"):
    if text.strip() == "":
        st.warning("⚠️ Please enter some text to translate.")
    else:
        try:
            translator = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            )

            translated_text = translator.translate(text)

            st.subheader("✅ Translated Text")
            st.success(translated_text)
            st.code(translated_text)

            # === TEXT TO SPEECH (FIXED) ===
            if enable_tts:
                tts = gTTS(text=translated_text, lang=languages[target_lang])

                audio_bytes = BytesIO()
                tts.write_to_fp(audio_bytes)

                st.audio(audio_bytes.getvalue(), format="audio/mp3")

        except Exception as e:
            st.error("❌ Translation failed. Please try again.")
            st.write(e)
