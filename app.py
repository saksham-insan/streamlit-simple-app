import streamlit as st

# Title
st.title("🌥️ Simple Cloud Deployment App")

# Input from user
name = st.text_input("Enter your name:")

# Button
if st.button("Say Hello"):
    st.success(f"Hello, {name}! 🎉 Welcome to Streamlit Cloud Deployment 🚀")

# Extra feature
st.write("This is a demo project for **Cloud Computing Assignment**.")
