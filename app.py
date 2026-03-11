import streamlit as st

st.title("AI Architecture Designer")

st.write("Enter a project idea and the system will suggest an AI architecture.")

idea = st.text_input("Enter your project idea")

if st.button("Generate Architecture"):

    architecture = f"""
### Architecture for: {idea}

Frontend
- Streamlit or React interface

Backend
- Python FastAPI service

AI Model
- Transformer based model depending on the task

Data Pipeline
User Input → Preprocessing → Model Inference → Response

Cloud Infrastructure
- AWS EC2 for backend services
- AWS S3 for data storage
- AWS Bedrock for AI model access

Scaling Strategy
- Load balancer
- Containerized deployment
"""

    st.markdown(architecture)