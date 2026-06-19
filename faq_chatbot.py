import streamlit as st

faq = {
    "what is ai":
        "Artificial Intelligence is the simulation of human intelligence.",

    "what is machine learning":
        "Machine learning is a subset of AI.",

    "who developed python":
        "Python was developed by Guido van Rossum.",

    "what is python":
        "Python is a programming language."
}

st.title("FAQ Chatbot")

question = st.text_input("Ask your question")

if st.button("Submit"):

    question = question.lower()

    if question in faq:
        st.success(faq[question])
    else:
        st.error("Sorry, I don't know the answer.")
        