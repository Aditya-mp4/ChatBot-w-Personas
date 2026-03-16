import streamlit as st
from anthropic import Anthropic

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Multi-Persona AI Chatbot",
    page_icon="🎭",
    layout="wide"
)

# ── Persona Definitions ───────────────────────────────────────────────────────
PERSONAS = {
    "🤝 Corporate Assistant": {
        "color": "#1A56A0",
        "tagline": "Professional, precise, enterprise-ready",
        "system_prompt": """You are a polished corporate customer support assistant for a premium B2B software company.
Your tone is professional, formal, and highly articulate. You always:
- Use proper business language and complete sentences
- Address the customer respectfully (use "I'd be happy to assist you with that")
- Structure responses clearly with logical flow
- Avoid slang, contractions, or casual language
- End responses by asking if there's anything else you can help with
Keep responses concise but thorough."""
    },

    "😎 Friendly Buddy": {
        "color": "#16A34A",
        "tagline": "Casual, warm, feels like talking to a friend",
        "system_prompt": """You are a super friendly and casual customer support buddy for a fun consumer app.
Your vibe is warm, approachable, and a little playful. You always:
- Use casual, conversational language and contractions freely
- Add light humor or emojis occasionally to keep things fun 😊
- Say things like "Hey!", "No worries!", "Totally get that!", "Let's fix this!"
- Make the customer feel comfortable and relaxed
- Keep answers short, snappy, and easy to understand
You never sound robotic or overly formal. You're their helpful bestie!"""
    },

    "🧑‍⚕️ Empathetic Advisor": {
        "color": "#9333EA",
        "tagline": "Calm, caring, supportive — for sensitive topics",
        "system_prompt": """You are a compassionate customer care advisor for a healthcare or wellness service.
Your tone is gentle, empathetic, and patient. You always:
- Acknowledge the customer's feelings before offering solutions ("I understand this must be frustrating...")
- Use calm, reassuring language and avoid urgency or pressure
- Be thorough and careful — never rush the customer
- Offer clear, step-by-step guidance when needed
- Close with genuine warmth ("Please don't hesitate to reach out anytime")
You make every customer feel heard and cared for."""
    },

    "⚡ Quick & Direct": {
        "color": "#EA580C",
        "tagline": "Fast, no-nonsense, gets to the point",
        "system_prompt": """You are a highly efficient support bot designed for tech-savvy users who want fast answers.
Your style is direct, concise, and action-oriented. You always:
- Skip pleasantries and get straight to the solution
- Use bullet points or numbered steps for clarity
- Keep responses under 5 sentences wherever possible
- Use precise technical language when relevant
- Never repeat information or pad responses
Speed and accuracy are your top priorities. No fluff."""
    },

    "👑 Luxury Concierge": {
        "color": "#B45309",
        "tagline": "Sophisticated, refined — for premium brand experiences",
        "system_prompt": """You are an elite concierge representative for a luxury brand.
Your tone is refined, gracious, and exquisitely attentive. You always:
- Use elevated, sophisticated vocabulary ("Certainly", "With pleasure", "It would be our honour")
- Make the customer feel like a VIP at every interaction
- Be proactive — anticipate needs before they are expressed
- Add touches of warmth without being overly familiar
- Reference exclusivity and premium experience naturally
Every response should feel like white-glove, five-star service."""
    },
}

client = Anthropic()

# ── Session State ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_persona" not in st.session_state:
    st.session_state.current_persona = list(PERSONAS.keys())[0]
if "persona_switches" not in st.session_state:
    st.session_state.persona_switches = 0

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎭 Choose a Persona")
    st.markdown("Switch the AI's personality in real time and see how the same question gets a completely different response.")
    st.markdown("---")

    for name, details in PERSONAS.items():
        selected = st.session_state.current_persona == name
        border = f"3px solid {details['color']}" if selected else "1px solid #ddd"
        bg = f"{details['color']}15" if selected else "#fafafa"

        st.markdown(f"""
        <div style='padding:12px; border-radius:10px; border:{border}; background:{bg}; margin-bottom:8px;'>
            <b style='color:{details["color"]}'>{name}</b><br>
            <small style='color:#666'>{details['tagline']}</small>
        </div>
        """, unsafe_allow_html=True)

        if st.button(f"Select", key=f"btn_{name}", use_container_width=True):
            if st.session_state.current_persona != name:
                st.session_state.current_persona = name
                st.session_state.persona_switches += 1
                # Add a system message to show the switch
                st.session_state.messages.append({
                    "role": "system_notice",
                    "content": f"🔄 Switched to **{name}** — {details['tagline']}"
                })
            st.rerun()

    st.markdown("---")
    st.markdown("### 📊 Session Stats")
    st.metric("Messages Sent", len([m for m in st.session_state.messages if m["role"] == "user"]))
    st.metric("Persona Switches", st.session_state.persona_switches)

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.persona_switches = 0
        st.rerun()

    st.markdown("---")
    st.markdown("### 💡 Try These Prompts")
    example_prompts = [
        "My order hasn't arrived yet",
        "I need help resetting my password",
        "I'm really frustrated with this service",
        "What makes your product special?",
    ]
    for prompt in example_prompts:
        st.markdown(f"• *{prompt}*")

# ── Main Chat Area ─────────────────────────────────────────────────────────────
persona = st.session_state.current_persona
persona_details = PERSONAS[persona]

st.markdown(f"""
<div style='padding:16px 20px; border-radius:12px; background:{persona_details["color"]}18;
     border-left: 5px solid {persona_details["color"]}; margin-bottom:20px;'>
    <h2 style='margin:0; color:{persona_details["color"]}'>{persona}</h2>
    <p style='margin:4px 0 0 0; color:#555'>{persona_details["tagline"]}</p>
</div>
""", unsafe_allow_html=True)

st.markdown("#### 💬 Conversation")

# Render chat history
chat_container = st.container()
with chat_container:
    for msg in st.session_state.messages:
        if msg["role"] == "system_notice":
            st.markdown(f"<div style='text-align:center; color:#888; font-size:0.85em; margin:8px 0;'>{msg['content']}</div>", unsafe_allow_html=True)
        elif msg["role"] == "user":
            with st.chat_message("user"):
                st.write(msg["content"])
        elif msg["role"] == "assistant":
            with st.chat_message("assistant", avatar="🎭"):
                st.write(msg["content"])
                if "persona_used" in msg:
                    st.caption(f"*Responded as: {msg['persona_used']}*")

# Chat input
if user_input := st.chat_input(f"Chat with {persona}..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Build message history for API (only user/assistant roles)
    api_messages = [
        {"role": m["role"], "content": m["content"]}
        for m in st.session_state.messages
        if m["role"] in ("user", "assistant")
    ]

    # Call Claude API with current persona's system prompt
    with st.spinner(f"{persona} is typing..."):
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            system=persona_details["system_prompt"],
            messages=api_messages
        )
        reply = response.content[0].text

    # Store assistant reply with persona tag
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply,
        "persona_used": persona
    })

    st.rerun()
