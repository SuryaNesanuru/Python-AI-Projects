import streamlit as st
import os
from dotenv import load_dotenv
from src.transcriber import transcribe_audio
from src.summarizer import summarize_meeting

load_dotenv()

st.set_page_config(page_title="AI Meeting Notes Summarizer", layout="wide")

st.title("🎙️ AI Meeting Notes Summarizer")
st.markdown("Upload a transcript or audio file to generate a summary and action items.")

tab1, tab2 = st.tabs(["Audio Upload", "Transcript Paste"])

with tab1:
    uploaded_audio = st.file_uploader("Upload audio file", type=["mp3", "wav", "m4a"])
    if uploaded_audio:
        if st.button("Process Audio"):
            with st.spinner("Transcribing audio..."):
                try:
                    # Save temporary file
                    with open("temp_audio.mp3", "wb") as f:
                        f.write(uploaded_audio.read())
                    
                    transcript = transcribe_audio("temp_audio.mp3")
                    st.session_state['transcript'] = transcript
                    st.success("Transcription Complete!")
                    os.remove("temp_audio.mp3")
                except Exception as e:
                    st.error(f"Transcription failed: {str(e)}")

with tab2:
    transcript_input = st.text_area("Paste meeting transcript here", height=300)
    if st.button("Process Transcript"):
        st.session_state['transcript'] = transcript_input

# Show analysis if transcript is available
if 'transcript' in st.session_state:
    st.markdown("---")
    with st.spinner("Analyzing meeting notes..."):
        try:
            analysis = summarize_meeting(st.session_state['transcript'])
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Summary")
                st.write(analysis['summary'])
                
                st.subheader("Key Decisions")
                for decision in analysis['key_decisions']:
                    st.write(f"✅ {decision}")
                    
            with col2:
                st.subheader("Action Items")
                for item in analysis['action_items']:
                    st.write(f"⬜ {item}")
                    
            with st.expander("Show Full Transcript"):
                st.write(st.session_state['transcript'])
                
        except Exception as e:
            st.error(f"Analysis failed: {str(e)}")
