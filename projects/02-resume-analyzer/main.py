import streamlit as st
import os
from dotenv import load_dotenv
from src.pdf_extractor import extract_text_from_pdf
from src.analyzer import analyze_resume

load_dotenv()

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("📄 AI Resume Analyzer")
st.markdown("Upload your resume in PDF format to get an AI-powered score and improvement suggestions.")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    with st.spinner("Analyzing resume..."):
        try:
            # Extract text
            resume_text = extract_text_from_pdf(uploaded_file)
            
            # Analyze
            analysis = analyze_resume(resume_text)
            
            # Display results
            st.success("Analysis Complete!")
            
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.metric("Resume Score", f"{analysis['score']}/100")
                st.subheader("Summary")
                st.write(analysis['summary'])
                
            with col2:
                st.subheader("Improvement Areas")
                for area in analysis['improvement_areas']:
                    st.write(f"- {area}")
                
                st.subheader("Suggested Bullet Points")
                for original, suggested in analysis['rewritten_bullets'].items():
                    with st.expander(f"Original: {original[:50]}..."):
                        st.write(f"**Suggested:** {suggested}")
                        
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")

st.sidebar.markdown("---")
st.sidebar.info("Built with Streamlit & OpenAI")
