import deepl
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()

deepl_key = os.getenv("DEEPL_KEY")
auth_key = deepl_key
deepl_client = deepl.DeepLClient(auth_key)

st.set_page_config(page_title="LingoMan", page_icon=":left_speech_bubble:")

st.header(":left_speech_bubble: LingoMan")


target_language = st.selectbox(
    label=" :red[Translate to]",
    options= ["EN-US", "DE", "EN-GB"],
)

text_to_translate = st.text_area(":red[Input text]", height=300)


if st.button("Translate"):
    result = deepl_client.translate_text(text_to_translate, target_lang= target_language)

    if result:
        st.write(f":robot_face:  {result}")
