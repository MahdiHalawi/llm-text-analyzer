import streamlit as st
import anthropic
import json
import os
from dotenv import load_dotenv
load_dotenv()


st.set_page_config(page_title="AI Text Analyzer", page_icon="🧠")
st.title("🧠 Advanced Text Analyzer")
st.write("Powered by Claude — multiple AI analysis tools in one app!")

# Initialize client
@st.cache_resource
def get_client():
    return  anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def ask_claude(system, user, temperature=0.3):
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1000,
        temperature=temperature,
        system=system,
        messages=[{"role": "user", "content": user}]
    )
    return message.content[0].text

# ── Sidebar — Tool Selection ─────────────────────────────
st.sidebar.title("🛠️ Select Tool")
tool = st.sidebar.radio("Choose analysis type:", [
    "📊 Sentiment Analysis",
    "📝 Summarization",
    "🎯 Key Points Extraction",
    "🌍 Translation",
    "❓ Q&A"
])

# ── Main Input ───────────────────────────────────────────
st.markdown("---")
text_input = st.text_area("Enter your text here:",
                           height=200,
                           placeholder="Paste any text...")

# ── Tool 1 — Sentiment Analysis ──────────────────────────
if tool == "📊 Sentiment Analysis":
    st.subheader("📊 Sentiment Analysis")

    if st.button("Analyze Sentiment"):
        if text_input.strip():
            with st.spinner("Analyzing..."):
                result = ask_claude(
                    system="""You are a sentiment analyzer.
                    Always respond in valid JSON only.
                    No extra text, no markdown.""",
                    user=f"""Analyze the sentiment of this text.
Return exactly this JSON:
{{
    "sentiment": "positive/negative/neutral",
    "confidence": 0.0-1.0,
    "emotions": ["emotion1", "emotion2"],
    "reason": "one sentence explanation"
}}

Text: {text_input}"""
                )
                try:
                    data = json.loads(result)
                    col1, col2 = st.columns(2)
                    with col1:
                        sentiment = data['sentiment']
                        if sentiment == 'positive':
                            st.success(f"😊 {sentiment.upper()}")
                        elif sentiment == 'negative':
                            st.error(f"😞 {sentiment.upper()}")
                        else:
                            st.info(f"😐 {sentiment.upper()}")
                        st.metric("Confidence",
                                 f"{data['confidence']:.0%}")
                    with col2:
                        st.write("**Emotions detected:**")
                        for emotion in data['emotions']:
                            st.write(f"• {emotion}")
                    st.write(f"**Reason:** {data['reason']}")
                except:
                    st.write(result)
        else:
            st.warning("Please enter some text!")

# ── Tool 2 — Summarization ───────────────────────────────
elif tool == "📝 Summarization":
    st.subheader("📝 Summarization")

    length = st.select_slider(
        "Summary length:",
        options=["Very Short", "Short", "Medium", "Detailed"]
    )

    length_map = {
        "Very Short": "1-2 sentences",
        "Short": "3-4 sentences",
        "Medium": "1 paragraph",
        "Detailed": "2-3 paragraphs"
    }

    if st.button("Summarize"):
        if text_input.strip():
            with st.spinner("Summarizing..."):
                result = ask_claude(
                    system="You are an expert text summarizer.",
                    user=f"""Summarize this text in {length_map[length]}.
Be concise and capture the main points.

Text: {text_input}"""
                )
                st.markdown("### 📋 Summary")
                st.write(result)

                # Word count comparison
                original_words = len(text_input.split())
                summary_words = len(result.split())
                reduction = (1 - summary_words/original_words) * 100

                st.markdown("---")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Original", f"{original_words} words")
                with col2:
                    st.metric("Summary", f"{summary_words} words")
                with col3:
                    st.metric("Reduction", f"{reduction:.0f}%")
        else:
            st.warning("Please enter some text!")

# ── Tool 3 — Key Points ──────────────────────────────────
elif tool == "🎯 Key Points Extraction":
    st.subheader("🎯 Key Points Extraction")

    num_points = st.slider("Number of key points:", 3, 10, 5)

    if st.button("Extract Key Points"):
        if text_input.strip():
            with st.spinner("Extracting..."):
                result = ask_claude(
                    system="""You are a key points extractor.
                    Return only a JSON array of strings.
                    No extra text.""",
                    user=f"""Extract exactly {num_points} key points.
Return as JSON array:
["point 1", "point 2", "point 3"...]

Text: {text_input}"""
                )
                try:
                    points = json.loads(result)
                    st.markdown("### 🎯 Key Points")
                    for i, point in enumerate(points, 1):
                        st.write(f"**{i}.** {point}")
                except:
                    st.write(result)
        else:
            st.warning("Please enter some text!")

# ── Tool 4 — Translation ─────────────────────────────────
elif tool == "🌍 Translation":
    st.subheader("🌍 Translation")

    languages = [
        "Arabic", "French", "Spanish", "German",
        "Italian", "Japanese", "Chinese", "Portuguese"
    ]
    target_lang = st.selectbox("Translate to:", languages)

    if st.button("Translate"):
        if text_input.strip():
            with st.spinner(f"Translating to {target_lang}..."):
                result = ask_claude(
                    system=f"""You are a professional translator.
                    Translate accurately to {target_lang}.
                    Return only the translation, nothing else.""",
                    user=f"Translate this to {target_lang}:\n\n{text_input}",
                    temperature=0.1
                )
                st.markdown(f"### 🌍 {target_lang} Translation")
                st.write(result)
        else:
            st.warning("Please enter some text!")

# ── Tool 5 — Q&A ─────────────────────────────────────────
elif tool == "❓ Q&A":
    st.subheader("❓ Ask Questions About Your Text")
    st.write("Paste a document above, then ask questions about it!")

    question = st.text_input("Your question:",
                             placeholder="What is the main topic?")

    if st.button("Ask"):
        if text_input.strip() and question.strip():
            with st.spinner("Thinking..."):
                result = ask_claude(
                    system="""You are a helpful Q&A assistant.
                    Answer questions based ONLY on the provided text.
                    If the answer is not in the text, say so clearly.""",
                    user=f"""Text:
{text_input}

Question: {question}

Answer based only on the text above."""
                )
                st.markdown("### 💬 Answer")
                st.write(result)
        else:
            st.warning("Please enter both text and a question!")