import streamlit as st
import streamlit.components.v1 as components
from agents_ui import Coordinator
from memory import Memory
from logger import UILogger

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Agent Mission Control",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- UNIQUE CSS (Holographic / Mission Control) ----------------
CSS = """
<style>
/* Hide Streamlit default chrome */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

:root {
  --bg0: #070A12;
  --bg1: rgba(255,255,255,0.05);
  --line: rgba(255,255,255,0.10);
  --glow: rgba(0,255,170,0.22);
  --txt: rgba(255,255,255,0.92);
  --muted: rgba(255,255,255,0.62);
  --accent: #00FFAA;
  --accent2: #7C3AED;
  --warn: #FFB020;
  --danger: #FF3D71;
  --radius: 18px;
}

.stApp {
  background:
    radial-gradient(1200px 600px at 20% 10%, rgba(124,58,237,0.16), transparent 60%),
    radial-gradient(1000px 600px at 80% 20%, rgba(0,255,170,0.12), transparent 55%),
    radial-gradient(800px 500px at 40% 90%, rgba(255,176,32,0.10), transparent 55%),
    linear-gradient(180deg, #05070D, #070A12 60%, #05070D);
  color: var(--txt);
}

.block-container {
  padding-top: 1.2rem;
  padding-bottom: 1.2rem;
}

.holo {
  border: 1px solid var(--line);
  background: linear-gradient(180deg, rgba(255,255,255,0.06), rgba(255,255,255,0.03));
  box-shadow: 0 0 0 1px rgba(0,0,0,0.15), 0 20px 70px rgba(0,0,0,0.55);
  border-radius: var(--radius);
  padding: 14px 16px;
  position: relative;
  overflow: hidden;
}

.holo:before {
  content:"";
  position:absolute;
  inset:-2px;
  background: radial-gradient(500px 120px at 10% 20%, var(--glow), transparent 65%);
  opacity: 0.8;
  pointer-events:none;
}

.kicker {
  font-size: 0.78rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--muted);
}

.title {
  font-size: 1.6rem;
  font-weight: 800;
  margin: 0.2rem 0 0.6rem 0;
}

.badge {
  display:inline-block;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 0.78rem;
  border: 1px solid var(--line);
  background: rgba(255,255,255,0.04);
  margin-right: 6px;
}

.msg {
  border: 1px solid var(--line);
  background: rgba(255,255,255,0.04);
  border-radius: 16px;
  padding: 10px 12px;
  margin: 10px 0;
}

.msg.user {
  border-left: 4px solid var(--accent);
}

.msg.assistant {
  border-left: 4px solid var(--accent2);
}

.msg .who {
  font-size: 0.78rem;
  color: var(--muted);
  margin-bottom: 4px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.trace {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
  font-size: 0.86rem;
  line-height: 1.4;
  color: rgba(255,255,255,0.84);
}

hr.soft {
  border: none;
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--line), transparent);
  margin: 12px 0;
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
def init_state():
    if "initialized" not in st.session_state:
        st.session_state.initialized = True
        st.session_state.logger = UILogger()
        st.session_state.coordinator = Coordinator(st.session_state.logger)
        st.session_state.memory = Memory()
        st.session_state.messages = [{"role": "assistant", "content": "🛰️ Mission Control online. What’s the objective?"}]
        st.session_state.logs = []

init_state()

# ---------------- SIDEBAR CONTROL DECK ----------------
with st.sidebar:
    st.markdown('<div class="holo">', unsafe_allow_html=True)
    st.markdown('<div class="kicker">Control Deck</div>', unsafe_allow_html=True)
    st.markdown('<div class="title">Systems</div>', unsafe_allow_html=True)

    show_trace = st.toggle("Show Agent Trace", value=True)
    show_radar = st.toggle("Show Collaboration Radar", value=True)
    max_logs = st.slider("Trace Buffer", 10, 200, 60, 5)

    st.markdown('<hr class="soft">', unsafe_allow_html=True)
    st.markdown("**Quick Actions**")
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = [{"role": "assistant", "content": "🛰️ Mission Control reset. New objective?"}]
        st.session_state.logs.clear()
        st.rerun()

    if st.button("🧠 Clear Memory"):
        st.session_state.memory.clear_memory()
        st.session_state.logs.append({"agent": "MEMORY", "message": "Memory wiped by operator.", "timestamp": "—"})
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    """
<div class="holo">
  <div class="kicker">Multi-Agent Interface</div>
  <div class="title">Agent Mission Control</div>
  <span class="badge">Coordinator</span>
  <span class="badge">Research</span>
  <span class="badge">Analysis</span>
  <span class="badge">Memory</span>
</div>
""",
    unsafe_allow_html=True,
)

st.write("")

# ---------------- MAIN LAYOUT ----------------
left, right = st.columns([1.25, 1], gap="large")

# ---- LEFT: Conversation as custom cards (unique UI vs standard chat bubbles) ----
with left:
    st.markdown('<div class="holo">', unsafe_allow_html=True)
    st.markdown('<div class="kicker">Conversation Stream</div>', unsafe_allow_html=True)

    for m in st.session_state.messages:
        role = m.get("role", "assistant")
        content = m.get("content", "")
        cls = "user" if role == "user" else "assistant"
        who = "Operator" if role == "user" else "System"
        st.markdown(
            f"""
            <div class="msg {cls}">
              <div class="who">{who}</div>
              <div>{content}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('</div>', unsafe_allow_html=True)

    user_input = st.text_input("🎯 Enter objective", placeholder="Ask something…", label_visibility="visible")

    colA, colB = st.columns([1, 1])
    with colA:
        launch = st.button("🚀 Launch Task", use_container_width=True)
    with colB:
        ping = st.button("📡 Ping Memory", use_container_width=True)

    if launch and user_input.strip():
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.spinner("Agents executing…"):
            response = st.session_state.coordinator.process_query(user_input, st.session_state.memory)

        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

    if ping and user_input.strip():
        hits = st.session_state.memory.search_similar(user_input)
        preview = hits[:5] if hits else []
        st.session_state.messages.append({"role": "user", "content": f"(memory) {user_input}"})
        if not preview:
            st.session_state.messages.append({"role": "assistant", "content": "🧠 No relevant memory found."})
        else:
            formatted = "\n".join([f"- {h.get('assistant','')}" for h in preview])
            st.session_state.messages.append({"role": "assistant", "content": f"🧠 Memory hits:\n{formatted}"})
        st.rerun()

# ---- RIGHT: Radar + Trace (collaboration visualization) ----
with right:
    # Collaboration Radar (custom SVG → unique)
    if show_radar:
        st.markdown('<div class="holo">', unsafe_allow_html=True)
        st.markdown('<div class="kicker">Collaboration Radar</div>', unsafe_allow_html=True)

        logs = st.session_state.logs[-max_logs:]
        last_agent = logs[-1]["agent"] if logs else "COORDINATOR"

        # Highlight the last agent that spoke
        svg = f"""
        <svg width="100%" height="260" viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <radialGradient id="g" cx="50%" cy="50%" r="60%">
              <stop offset="0%" stop-color="rgba(0,255,170,0.22)"/>
              <stop offset="70%" stop-color="rgba(124,58,237,0.12)"/>
              <stop offset="100%" stop-color="rgba(255,255,255,0.02)"/>
            </radialGradient>
            <filter id="glow">
              <feGaussianBlur stdDeviation="4" result="coloredBlur"/>
              <feMerge>
                <feMergeNode in="coloredBlur"/>
                <feMergeNode in="SourceGraphic"/>
              </feMerge>
            </filter>
          </defs>

          <rect x="0" y="0" width="600" height="260" rx="18" fill="url(#g)" stroke="rgba(255,255,255,0.10)"/>

          <circle cx="300" cy="130" r="72" fill="rgba(255,255,255,0.03)" stroke="rgba(255,255,255,0.10)"/>
          <circle cx="300" cy="130" r="110" fill="none" stroke="rgba(255,255,255,0.08)"/>
          <circle cx="300" cy="130" r="145" fill="none" stroke="rgba(255,255,255,0.06)"/>

          <!-- Nodes -->
          <g filter="url(#glow)">
            <circle cx="300" cy="60" r="15" fill="{ 'rgba(0,255,170,0.95)' if last_agent=='COORDINATOR' else 'rgba(255,255,255,0.40)' }"/>
            <text x="300" y="30" text-anchor="middle" fill="rgba(255,255,255,0.85)" font-size="14">COORDINATOR</text>

            <circle cx="170" cy="150" r="14" fill="{ 'rgba(0,255,170,0.95)' if 'RESEARCH' in last_agent else 'rgba(255,255,255,0.40)' }"/>
            <text x="170" y="185" text-anchor="middle" fill="rgba(255,255,255,0.85)" font-size="14">RESEARCH</text>

            <circle cx="430" cy="150" r="14" fill="{ 'rgba(0,255,170,0.95)' if 'ANALYSIS' in last_agent else 'rgba(255,255,255,0.40)' }"/>
            <text x="430" y="185" text-anchor="middle" fill="rgba(255,255,255,0.85)" font-size="14">ANALYSIS</text>

            <circle cx="300" cy="215" r="14" fill="{ 'rgba(0,255,170,0.95)' if 'MEMORY' in last_agent else 'rgba(255,255,255,0.40)' }"/>
            <text x="300" y="245" text-anchor="middle" fill="rgba(255,255,255,0.85)" font-size="14">MEMORY</text>
          </g>

          <!-- Links -->
          <line x1="300" y1="60" x2="170" y2="150" stroke="rgba(255,255,255,0.10)"/>
          <line x1="300" y1="60" x2="430" y2="150" stroke="rgba(255,255,255,0.10)"/>
          <line x1="300" y1="60" x2="300" y2="215" stroke="rgba(255,255,255,0.10)"/>
        </svg>
        """
        components.html(svg, height=275)
        st.markdown('</div>', unsafe_allow_html=True)

    # Trace Console
    if show_trace:
        st.markdown('<div class="holo">', unsafe_allow_html=True)
        st.markdown('<div class="kicker">Agent Trace Console</div>', unsafe_allow_html=True)

        logs = st.session_state.logs[-max_logs:]
        if not logs:
            st.markdown('<div class="trace">No trace yet. Launch a task.</div>', unsafe_allow_html=True)
        else:
            for e in logs[::-1]:
                agent = e.get("agent", "UNKNOWN")
                ts = e.get("timestamp", "—")
                msg = e.get("message", "")
                st.markdown(
                    f'<div class="trace"><b>[{ts}]</b> <span style="opacity:.9">{agent}</span> → {msg}</div>',
                    unsafe_allow_html=True
                )

        st.markdown('</div>', unsafe_allow_html=True)
