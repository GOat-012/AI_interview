import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Interviewer", page_icon="🎙️")

# 1. YOUR API KEY
GOOGLE_API_KEY = "AIzaSyCZU4ywLRw8-Ha_EiG818YWz5SWR8gJ4CQ"
genai.configure(api_key=GOOGLE_API_KEY)

# 2. AUTO-DETECT MODEL NAME
if "model_name" not in st.session_state:
    try:
        # This looks through all models available to YOUR key
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        if available_models:
            # We pick the first one that works (usually gemini-1.5-flash or gemini-pro)
            st.session_state.model_name = available_models[0]
        else:
            st.error("No compatible Gemini models found for this API key.")
    except Exception as e:
        st.error(f"Failed to list models: {e}")

# Setup the model using the detected name
if "model_name" in st.session_state:
    model = genai.GenerativeModel(st.session_state.model_name)
    st.sidebar.success(f"Connected to: {st.session_state.model_name}")

st.title("🤖 AI Job Interview Simulator")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I'm your AI interviewer. What role are you applying for today?"}]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Type your answer here..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        # Create the prompt for the AI
        response = model.generate_content(prompt)
        
        with st.chat_message("assistant"):
            st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
    except Exception as e:
        st.error(f"AI Error: {e}")