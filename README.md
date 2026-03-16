# 🎭 Multi-Persona AI Chatbot

A Streamlit app that demonstrates real-time AI personality switching — one chatbot, five distinct customer-facing personas.

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install streamlit anthropic
```

### 2. Set your Anthropic API key
```bash
# On Mac/Linux
export ANTHROPIC_API_KEY="your-api-key-here"

# On Windows
set ANTHROPIC_API_KEY=your-api-key-here
```
Get your free API key at: https://console.anthropic.com

### 3. Run the app
```bash
streamlit run persona_chatbot.py
```

App opens at: http://localhost:8501

---

## 🎯 Features

- **5 distinct personas** switchable in real time:
  - 🤝 Corporate Assistant — formal, B2B professional tone
  - 😎 Friendly Buddy — casual, fun, consumer-facing
  - 🧑‍⚕️ Empathetic Advisor — calm, caring, for sensitive contexts
  - ⚡ Quick & Direct — fast, no-nonsense, tech-savvy
  - 👑 Luxury Concierge — refined, white-glove, premium brand

- **Live persona switching** mid-conversation to compare responses
- **Session stats** tracking messages sent and persona switches
- **Example prompts** to quickly test tone differences
- **Full conversation memory** within each session

---

## 📄 Resume Description (copy-paste ready)

**Multi-Persona AI Chatbot** | Python, Streamlit, Claude API (Anthropic)
- Built a real-time chatbot application that switches between 5 distinct customer-facing AI personas using prompt engineering
- Designed system prompts to control tone, vocabulary, formality, and response structure for each persona
- Demonstrated how prompt design directly shapes AI output tonality — from corporate formal to luxury concierge
- Integrated Anthropic's Claude API with full conversation history management and a clean Streamlit UI
