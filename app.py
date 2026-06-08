import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
import re

# ==========================================
# Load Environment Variables
# ==========================================
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ GEMINI_API_KEY not found in .env file")
    st.stop()

# ==========================================
# Configure Gemini
# ==========================================
genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

# ==========================================
# Page Configuration
# ==========================================
st.set_page_config(
    page_title="AI Code Mentor",
    page_icon="🧠",
    layout="wide"
)

# ==========================================
# Header
# ==========================================
st.title("🧠 AI Code Mentor")

st.caption(
    "Review code, learn concepts, and build responsible software using AI."
)

st.divider()

# ==========================================
# Language Selection
# ==========================================
language = st.selectbox(
    "Programming Language",
    [
        "Python",
        "Java",
        "C++",
        "JavaScript",
        "C",
        "Go"
    ]
)

# ==========================================
# Code Input
# ==========================================
code = st.text_area(
    "Paste your code",
    height=300,
    placeholder="Paste your code here..."
)

# ==========================================
# Review Button
# ==========================================
if st.button("🚀 Analyze Code"):

    if not code.strip():
        st.warning("Please paste some code.")
    else:

        prompt = f"""
You are an expert {language} software engineer.

Review this code briefly.

Provide ONLY the following sections:

# Overall Score
Give a score out of 10.

# Complexity Analysis
Time Complexity:
Space Complexity:
Complexity Level (Low/Medium/High)

# Critical Issues
Maximum 3 bullet points.

# Improvements
Maximum 3 bullet points.

# Good Points
Maximum 3 bullet points.

# Improved Code
Provide an improved version of the code.

# Developer Skill Assessment

Estimated Skill Level:
(Beginner / Intermediate / Advanced)

Strengths:
Maximum 3 bullet points.

Areas to Improve:
Maximum 3 bullet points.

Next Learning Goal:
One recommendation.

# Responsible Software Review
Accessibility: Good/Fair/Poor
Inclusivity: Good/Fair/Poor
Green Coding Score: X/10

Give one short suggestion.

# Learning Tip
One short beginner-friendly tip.

# Interview Question
One interview question related to the code.

Keep the total response under 350 words.
Be concise and easy to understand.

Code:
{code}
"""

        try:

            with st.spinner("🔍 Analyzing code..."):

                response = model.generate_content(prompt)

                review_text = response.text

            # ==========================================
            # Extract Score
            # ==========================================
            overall_score = "N/A"

            score_match = re.search(
                r"(\d+(?:\.\d+)?)\s*/\s*10",
                review_text
            )

            if score_match:
                overall_score = score_match.group(1)

            # ==========================================
            # Success
            # ==========================================
            st.success("✅ Analysis Complete")
            skill_level = "Unknown"

            if "Estimated Skill Level: Beginner" in review_text:
                skill_level = "Beginner"

            elif "Estimated Skill Level: Intermediate" in review_text:
                skill_level = "Intermediate"

            elif "Estimated Skill Level: Advanced" in review_text:
                skill_level = "Advanced"
            # ==========================================
            # Dashboard
            # ==========================================
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric(
                    "Status",
                    "Completed"
                )

            with col2:
                st.metric(
                    "AI Model",
                    "Gemini 2.5 Flash"
                )

            with col3:
                st.metric(
                    "Score",
                    f"{overall_score}/10"
                )

            with col4:
                st.metric(
                    "Skill Level",
                    skill_level
                )

            st.divider()

            # ==========================================
            # Submitted Code
            # ==========================================
            st.subheader("💻 Submitted Code")

            language_map = {
                "Python": "python",
                "Java": "java",
                "C++": "cpp",
                "JavaScript": "javascript",
                "C": "c",
                "Go": "go"
            }

            st.code(
                code,
                language=language_map.get(language, "python")
            )

            st.divider()

            # ==========================================
            # Review Output
            # ==========================================
            st.subheader("📋 Quick AI Review")

            st.markdown(review_text)

            st.divider()

            # ==========================================
            # Download Report
            # ==========================================
            st.download_button(
                label="📄 Download Report",
                data=review_text,
                file_name="AI_Code_Mentor_Report.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error("❌ Error while analyzing code")
            st.exception(e)

# ==========================================
# Footer
# ==========================================
st.divider()

st.caption(
    "Built with Streamlit + Gemini AI"
)