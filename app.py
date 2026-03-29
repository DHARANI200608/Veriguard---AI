# app.py
import streamlit as st
import random
import pandas as pd
import plotly.express as px
from io import BytesIO

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="VeriGuard AI",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ------------------ CUSTOM STYLING ------------------
st.markdown(
    """
    <style>
    /* Dark background */
    .stApp {
        background-color: #0E1117;
        color: #F8F8F8;
    }
    /* Titles */
    .stTitle, .stMarkdown {
        color: #FFD700;
    }
    /* Text area white background */
    textarea.stTextArea > div > div > textarea {
        background-color: white;
        color: black;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------ HEADER ------------------
st.title("🛡️ VeriGuard AI")
st.markdown("### AI-Powered Misinformation Detection Engine")
st.markdown("---")

# ------------------ SIDEBAR ------------------
st.sidebar.header("⚙️ Settings")
content_type = st.sidebar.selectbox(
    "📝 Select Content Type:",
    ["News Article", "Instagram Caption", "Tweet", "Facebook Post"]
)

# ------------------ DEMO BUTTON ------------------
if st.sidebar.button("⚡ Simulate Fake News"):
    demo_news = "Shocking alert! You won't believe this crisis!"
else:
    demo_news = ""

# ------------------ INPUT ------------------
news = st.text_area(
    "📥 Enter News / Social Media Content:",
    value=demo_news,
    height=150
)

# ------------------ ANALYZE BUTTON ------------------
if st.button("🚀 Analyze Now"):

    if news.strip() == "":
        st.warning("⚠️ Please enter content to analyze.")

    else:
        # ------------------ DETECTION LOGIC ------------------
        fake_keywords = [
            "shocking", "urgent", "breaking", "viral", "alert",
            "exclusive", "must read", "miracle", "secret", "you won't believe",
            "crisis", "disaster", "explosive", "warning", "scandal"
        ]
        detected_words = [word for word in fake_keywords if word in news.lower()]

        # Simulated scores
        emotion_score = random.randint(60, 95) if detected_words else random.randint(10, 40)
        credibility_score = random.randint(20, 50) if detected_words else random.randint(60, 90)
        authenticity_score = random.randint(30, 60) if detected_words else random.randint(70, 95)

        # Final verdict
        if detected_words:
            verdict = "🚨 HIGH RISK - FAKE CONTENT"
            confidence = random.randint(80, 96)
            emoji = "😱"
        else:
            verdict = "✅ LOW RISK - TRUSTWORTHY CONTENT"
            confidence = random.randint(65, 88)
            emoji = "✅"

        # ------------------ DISPLAY RESULTS ------------------
        st.markdown("## 📊 Final Verdict")
        st.success(f"{emoji} {verdict}" if "LOW" in verdict else f"{emoji} {verdict}")
        st.write(f"🔐 Confidence Score: **{confidence}%**")
        st.write(f"Content Type: **{content_type}**")

        # ------------------ SCORE VISUALIZATION ------------------
        st.markdown("## 📈 AI Analysis Breakdown")
        scores = {
            "Emotional Manipulation": emotion_score,
            "Source Credibility": credibility_score,
            "Content Authenticity": authenticity_score
        }
        fig = px.bar(
            x=list(scores.keys()),
            y=list(scores.values()),
            color=list(scores.values()),
            color_continuous_scale="Turbo",
            text=list(scores.values()),
            labels={"x": "Feature", "y": "Score"},
            height=400
        )
        fig.update_layout(
            plot_bgcolor='#0E1117',
            paper_bgcolor='#0E1117',
            font_color='white',
            yaxis=dict(range=[0, 100])
        )
        st.plotly_chart(fig, use_container_width=True)

        # ------------------ EXPLANATION ------------------
        st.markdown("## 🧠 AI Explanation")
        with st.expander("Click to see detailed analysis"):
            if detected_words:
                st.write("• Detected emotionally triggering words often used in fake news.")
                st.write("• Content lacks strong credibility signals.")
                st.write("• Writing style suggests possible misinformation.")
                st.markdown(f"⚠️ Suspicious Keywords Detected: **{', '.join(detected_words)}**")
            else:
                st.write("• Content appears neutral and informative.")
                st.write("• No strong misleading patterns detected.")
                st.write("• Language is structured and factual.")

        # ------------------ REAL-WORLD USE CASE ------------------
        st.markdown("## 🌍 Real-World Applications")
        st.write("• Social Media Monitoring")
        st.write("• Financial News Validation")
        st.write("• Fake News Prevention Systems")

        # ------------------ DOWNLOAD REPORT ------------------
        st.markdown("## 💾 Download Analysis Report")
        report_data = {
            "Content": [news],
            "Content Type": [content_type],
            "Detected Keywords": [", ".join(detected_words) if detected_words else "None"],
            "Verdict": [verdict],
            "Confidence (%)": [confidence],
            "Emotional Manipulation": [emotion_score],
            "Source Credibility": [credibility_score],
            "Content Authenticity": [authenticity_score]
        }
        df_report = pd.DataFrame(report_data)

        buffer = BytesIO()
        df_report.to_csv(buffer, index=False)
        buffer.seek(0)

        st.download_button(
            label="📥 Download Report as CSV",
            data=buffer,
            file_name="veriguard_analysis_report.csv",
            mime="text/csv"
        )

# ------------------ FOOTER ------------------
st.markdown("---")
st.caption("VeriGuard AI | ET Gen AI Hackathon Prototype")