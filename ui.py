import streamlit as st
from agent_app import agent_executor
import re

# --- Page Configuration ---
st.set_page_config(
    page_title="Reality Check",
    page_icon="🤖",
    layout="wide"
)

# --- Custom CSS for the Lavender Theme with a Static Disclaimer Box ---
custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');

    .stApp {
        background-color: #E6E6FA; /* Lavender */
        font-family: 'Inter', sans-serif;
    }
    
    /* --- NEW: Static Disclaimer Box Styles --- */
    .disclaimer-box {
        background-color: #FFF0F0; /* A very light pink/red to complement the text */
        border: 1px solid #DC143C; /* Crimson red border */
        border-radius: 8px;
        padding: 15px;
        margin: 20px auto; /* Adds space above and below */
        text-align: center;
        max-width: 800px;
    }
    .disclaimer-box p {
        color: #DC143C; /* Crimson red text */
        font-weight: 600;
        font-size: 16px;
        margin: 0;
    }

    /* --- Main UI Styles --- */
    h1 {
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        color: #333333;
        text-align: center;
        padding-top: 10px; /* Space between disclaimer and title */
        padding-bottom: 5px;
    }
    h1::after {
        content: ''; display: block; width: 80px; height: 3px;
        background-color: #483D8B; margin: 10px auto;
    }

    .stMarkdown p { font-family: 'Inter', sans-serif; color: #555555; text-align: center; }
    .stTextArea textarea {
        background-color: #FFFFFF; color: #1E1E1E; border: 1px solid #CCCCCC;
        font-family: 'Inter', sans-serif; border-radius: 8px; padding: 15px;
    }
    .stButton > button {
        font-family: 'Inter', sans-serif; background-color: #483D8B; color: #FFFFFF;
        border: none; padding: 20px 40px; font-weight: 600; font-size: 18px;
        border-radius: 8px;
    }

    /* --- Result Box Styles (Unchanged) --- */
    .result-box {
        border: 1px solid #DDDDDD; padding: 25px; margin-top: 30px;
        background-color: #FFFFFF; border-radius: 8px;
    }
    .result-box-true { border-left: 5px solid #2E8B57; }
    .result-box-false { border-left: 5px solid #B22222; }
    .result-box-uncertain { border-left: 5px solid #696969; }
    .result-box h2 { font-weight: 700; margin-top: 0; }
    .result-box-true h2 { color: #2E8B57; }
    .result-box-false h2 { color: #B22222; }
    .meta-info { display: flex; gap: 20px; align-items: center; margin-bottom: 20px; }
    .category-tag { background-color: #483D8B; color: white; padding: 5px 12px; border-radius: 15px; }
    .progress-bar { height: 100%; border-radius: 5px; }
    .progress-bar-true { background-color: #2E8B57; }
    .progress-bar-false { background-color: #B22222; }

</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# --- UI Layout ---

# --- NEW: HTML for the Static Disclaimer Box ---
disclaimer_html = """
<div class="disclaimer-box">
    <p>DISCLAIMER: DO NOT BELIEVE IN RUMOURS, SEARCH OUR WEBSITE FIRST</p>
</div>
"""
st.markdown(disclaimer_html, unsafe_allow_html=True)


st.title("Reality Check")
st.markdown("<p>An autonomous AI agent for advanced credibility analysis.</p>", unsafe_allow_html=True)
st.write("") 

user_input = st.text_area("Enter Claim for Analysis", height=150, label_visibility="collapsed", placeholder="e.g., A study proves that a four-day work week increases productivity.")

col1, col2, col3 = st.columns([2, 3, 2])
with col2:
    if st.button("Analyze Credibility"):
        if user_input:
            with st.spinner("Agent dispatched. Analyzing sources..."):
                try:
                    result = agent_executor.invoke({"input": user_input})
                    output_text = result["output"]

                    judgment_match = re.search(r"\*\*Judgment:\*\* (Likely True|Likely False|Uncertain)", output_text)
                    confidence_match = re.search(r"\*\*Confidence:\*\* (\d+)%", output_text)
                    category_match = re.search(r"\*\*Category:\*\* ([\w\s]+)", output_text)
                    reasoning_match = re.search(r"\*\*Reasoning:\*\*((.|\n)*)", output_text)

                    if judgment_match:
                        judgment = judgment_match.group(1)
                        confidence_val = confidence_match.group(1) if confidence_match else "50"
                        category = category_match.group(1).strip() if category_match else "N/A"
                        reasoning_text = reasoning_match.group(1).strip() if reasoning_match else ""
                        
                        box_class = "result-box-uncertain"
                        progress_class = "progress-bar-uncertain"
                        if "True" in judgment: 
                            box_class = "result-box-true"
                            progress_class = "progress-bar-true"
                        elif "False" in judgment: 
                            box_class = "result-box-false"
                            progress_class = "progress-bar-false"
                        
                        reasoning_html = ''.join([f'<li>{line.strip()}</li>' for line in reasoning_text.split('*') if line.strip()])

                        st.markdown(f"""
                        <div class="result-box {box_class}">
                            <h2>{judgment}</h2>
                            <div class="meta-info">
                                <strong>Confidence: {confidence_val}%</strong>
                                <span class="category-tag">{category}</span>
                            </div>
                            <div class="progress-bar-container" style="background-color: #f0f0f0; border-radius: 5px; height: 20px;">
                                <div class="progress-bar {progress_class}" style="width: {confidence_val}%;"></div>
                            </div>
                            <hr>
                            <strong>Reasoning:</strong>
                            <ul>{reasoning_html}</ul>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"<div class='result-box'><p>{output_text}</p></div>", unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Analysis failed: {e}")
        else:
            st.warning("Please enter a claim for analysis.")

