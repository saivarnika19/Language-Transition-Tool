import streamlit as st
from deep_translator import GoogleTranslator

st.title("Language Translation Tool")

text = st.text_area("Enter text to translate")

source = st.selectbox(
    "Source Language",
    ["en", "te", "hi", "ta", "fr"]
)

target = st.selectbox(
    "Target Language",
    ["te", "en", "hi", "ta", "fr"]
)

if st.button("Translate"):
    if text:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        st.success("Translated Text:")
        st.write(translated)
    else:
        st.warning("Please enter some text.")