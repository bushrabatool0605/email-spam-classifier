import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load('NBmodel.pkl')
features = joblib.load('features_names.pkl')

st.title("📧 Email Spam Classifier")

# Function to clear input
def clear_text():
    st.session_state.text_input = ""

# Input field with key
if 'text_input' not in st.session_state:
    st.session_state.text_input = ""

user_text = st.text_area("Paste your email here:", key="text_input")

# Predict button
if st.button("Predict"):
    # Input Processing
    input_vector = np.zeros(len(features))
    words = user_text.lower().split()
    
    for i, word in enumerate(features):
        input_vector[i] = words.count(word)
    
    # Prediction
    prediction = model.predict([input_vector])
    result = "🚨 SPAM" if prediction[0] == 1 else "✅ HAM (Safe)"
    
    st.subheader(f"Result: {result}")
    
    # "Clear" button jo text saaf kar dega
    st.button("Clear Input", on_click=clear_text)