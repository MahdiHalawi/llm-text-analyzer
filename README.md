# 🧠 Advanced Text Analyzer using Claude AI

A multi tool text analysis web app powered by Claude,
demonstrating advanced prompt engineering techniques
across 5 different NLP tasks.

## 🎯 Project Overview

This project shows how the **same LLM** can perform
completely different tasks by changing the prompt.
One Claude API + 5 different system prompts = 5 tools.

This is the core principle of LLM application development.

---

## 🛠️ Tools Inside

| Tool | What It Does | Prompt Technique |
|------|-------------|-----------------|
| 📊 Sentiment Analysis | Detects emotion + confidence | JSON output format |
| 📝 Summarization | Condenses text to chosen length | Role + length control |
| 🎯 Key Points | Extracts N key points | JSON array output |
| 🌍 Translation | Translates to 8 languages | Low temperature (0.1) |
| ❓ Q&A | Answers questions about text | Context + constraints |

---

## 🧠 Prompt Engineering Techniques Used

| Technique | Where Used |
|-----------|-----------|
| System prompts | Every tool — defines role |
| JSON output control | Sentiment + Key Points |
| Few-shot formatting | Key points array |
| Temperature tuning | 0.1 for translation, 0.3 for analysis |
| Negative prompting | "Return only JSON, no extra text" |
| Role prompting | "You are a professional translator" |

---

## 🔍 Key Insight

Tool 1: system = "You are a sentiment analyzer..."
Tool 2: system = "You are a summarizer..."
Tool 3: system = "You are a key points extractor..."
Tool 4: system = "You are a translator..."
Tool 5: system = "You are a Q&A assistant..."

Same function ask_claude() → different prompt → different app

The **prompt IS the application**. This is why prompt
engineering is the most valuable LLM skill.

---

## 🚀 How To Run

### 1. Clone the repo
```bash
git clone https://github.com/MahdiHalawi/llm-text-analyzer.git
cd llm-text-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up API key
Create a `.env` file:

ANTHROPIC_API_KEY=your_key_here

### 4. Run the app
```bash
streamlit run app.py
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Claude Haiku | LLM backbone |
| Anthropic API | Claude access |
| Streamlit | Web interface |
| python-dotenv | Secure API key management |

---

## ⚠️ Security Note

Never hardcode your API key in code.
Always use `.env` files and add them to `.gitignore`. ✅

## 👤 Mahdi Halawi
- [LinkedIn](https://www.linkedin.com/in/mahdi-halawi-31a8693a9/)
- [GitHub](https://github.com/MahdiHalawi)