"""Module initial responsible for the app interface."""

import streamlit as st

st.set_page_config(page_title="GPT Inventory", page_icon="📦")
st.header("Inventory assistant")

model_options = ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo", "gpt-4o-mini", "gpt-4o"]

selected_model = st.sidebar.selectbox(
    label="Select the LLM model", options=model_options
)

st.sidebar.markdown("### About")
st.sidebar.markdown("This assistant query an inventory database using a GPT model")

st.write("Do questions about the inventory products, prices and repositioning.")
user_question = st.text_input("What do you want to know about the inventory?")

if st.button("Submit"):
    if user_question:
        st.write(user_question)
    else:
        st.warning("You must add a question!")
