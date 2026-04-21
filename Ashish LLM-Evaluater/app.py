import streamlit as st
from evaluator import evaluate

st.title("LLM Response Evaluator")

prompt = st.text_area("Enter Prompt")
response_a = st.text_area("Response A")
response_b = st.text_area("Response B")

if st.button("Evaluate"):
    if prompt and response_a and response_b:
        result = evaluate(prompt, response_a, response_b)
        st.write(result)
    else:
        st.write("Please fill all fields")