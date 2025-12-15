import streamlit as st
from agents.coordinator import Coordinator
import time
import json

# ========== PROFESSIONAL NAVY DARK THEME ==========
st.set_page_config(
    page_title="🤖 Multi-Agent Research System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS for Enhanced Navy Dark Theme
st.markdown("""
<style>
    /* === MAIN BACKGROUND === */
    .stApp {
        background: linear-gradient(135deg, #0c0f1f 0%, #111827 100%);
        color: #f1f5f9;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* === HEADERS === */
    h1, h2, h3 {
        color: #e2e8f0 !important;
        font-weight: 700;
        letter-spacing: -0.025em;
    }
    
    h1 {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    /* === BLUE ROBOT ICON (PURE BLUE) === */
    .blue-robot-icon {
        color: #3b82f6 !important;
        text-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
        display: inline-block;
        margin-right: 10px;
    }
    
    /* === SIDEBAR === */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
        border-right: 1px solid #334155;
        box-shadow: 4px 0 20px rgba(0, 0, 0, 0.3);
    }
    
    .sidebar .sidebar-content {
        background: transparent !important;
    }
    
    /* === TEXT INPUT === */
    .stTextArea textarea {
        background: rgba(30, 41, 59, 0.8) !important;
        color: #f8fafc !important;
        border: 2px solid #475569 !important;
        border-radius: 12px !important;
        font-size: 16px !important;
        font-weight: 500;
        padding: 16px !important;
        transition: all 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.2) !important;
        background: rgba(30, 41, 59, 0.95) !important;
    }
    
    /* === BUTTONS === */
    .stButton > button {
        background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        letter-spacing: 0.025em;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 6px rgba(30, 64, 175, 0.2) !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 12px rgba(37, 99, 235, 0.3) !important;
    }
    
    /* Primary Button */
    div[data-testid="stButton"] button[kind="primary"] {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%) !important;
        border: 1px solid #60a5fa !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3) !important;
    }
    
    /* Secondary Button */
    div[data-testid="stButton"] button[kind="secondary"] {
        background: linear-gradient(135deg, #475569 0%, #334155 100%) !important;
        border: 1px solid #64748b !important;
    }
    
    /* === METRICS CARDS === */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.8) 0%, rgba(15, 23, 42, 0.9) 100%) !important;
        padding: 20px !important;
        border-radius: 12px !important;
        border: 1px solid #334155 !important;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2) !important;
        transition: transform 0.3s ease;
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
    }
    
    [data-testid="stMetricValue"] {
        color: #3b82f6 !important;
        font-size: 28px !important;
        font-weight: 700;
    }
    
    [data-testid="stMetricLabel"] {
        color: #cbd5e1 !important;
        font-weight: 600;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* === EXPANDERS === */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%) !important;
        color: #e2e8f0 !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        border-color: #475569 !important;
        background: linear-gradient(135deg, #1e293b 0%, #1e293b 100%) !important;
    }
    
    /* === RESPONSE BOX === */
    .response-box {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%) !important;
        padding: 24px !important;
        border-radius: 14px !important;
        border-left: 4px solid #3b82f6 !important;
        color: #f1f5f9 !important;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3) !important;
        margin: 24px 0 !important;
        line-height: 1.6;
    }
    
    .response-box h3, .response-box h4 {
        color: #e2e8f0 !important;
        margin-top: 16px;
        margin-bottom: 8px;
    }
    
    /* === CODE BLOCKS === */
    .stCode {
        background-color: #0f172a !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
        color: #93c5fd !important;
        font-family: 'Fira Code', 'Consolas', monospace;
        padding: 16px !important;
    }
    
    /* === DIVIDER === */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #475569, transparent);
        margin: 32px 0 !important;
    }
    
    /* === AGENT BADGES === */
    .agent-badge {
        display: inline-block;
        padding: 8px 16px;
        border-radius: 12px;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 0.05em;
        margin-right: 12px;
        margin-bottom: 12px;
        text-transform: uppercase;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .research-badge {
        background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%);
        color: white;
        border: 1px solid #3b82f6;
    }
    
    .analysis-badge {
        background: linear-gradient(135deg, #0c4a6e 0%, #075985 100%);
        color: white;
        border: 1px solid #0ea5e9;
    }
    
    .memory-badge {
        background: linear-gradient(135deg, #3730a3 0%, #4f46e5 100%);
        color: white;
        border: 1px solid #818cf8;
    }
    
    /* === FOOTER === */
    .footer {
        text-align: center;
        padding: 24px;
        color: #94a3b8;
        font-size: 13px;
        border-top: 1px solid #334155;
        margin-top: 48px;
        background: rgba(15, 23, 42, 0.5);
        border-radius: 12px;
    }
    
    /* === SCROLLBAR === */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(30, 41, 59, 0.3);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #475569 0%, #334155 100%);
        border-radius: 4px;
    }
    
    /* === STATUS INDICATORS === */
    .status-indicator {
        display: inline-block;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        margin-right: 8px;
    }
    
    .status-active {
        background-color: #10b981;
    }
    
    .status-idle {
        background-color: #f59e0b;
    }
    
    /* === GRADIENT TEXT === */
    .gradient-text {
        background: linear-gradient(90deg, #3b82f6 0%, #1d4ed8 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
    }
    
    /* === REMOVED HOVER RED EFFECTS & CLEANED UP === */
    * {
        transition: all 0.3s ease;
    }
    
    /* Clean professional look without excessive animations */
</style>
""", unsafe_allow_html=True)

# ========== INITIALIZE APP ==========
@st.cache_resource
def get_coordinator():
    """Initialize coordinator with caching"""
    return Coordinator()

# Initialize session state
if 'coordinator' not in st.session_state:
    st.session_state.coordinator = get_coordinator()
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'agent_status' not in st.session_state:
    st.session_state.agent_status = {
        'Research Agent': '🟢 Active',
        'Analysis Agent': '🟢 Active', 
        'Memory Agent': '🟢 Active'
    }

# ========== SIDEBAR ==========
with st.sidebar:
    st.markdown("## ⚙️ **SYSTEM CONTROL PANEL**")
    st.markdown("---")
    
    # Agent Status with clean indicators
    st.markdown("### 🤖 **AGENT STATUS**")
    for agent, status in st.session_state.agent_status.items():
        col1, col2, col3 = st.columns([1, 3, 2])
        with col1:
            st.markdown('<div class="status-indicator status-active"></div>', unsafe_allow_html=True)
        with col2:
            st.markdown(f"**{agent}**")
        with col3:
            st.markdown(f"`{status}`")
    
    st.markdown("---")
    
    # Example Queries with clean styling
    st.markdown("### 📋 **QUICK QUERIES**")
    
    quick_queries = {
        "🧠 **Neural Networks**": "What are the main types of neural networks?",
        "⚡ **Transformers**": "Research transformer architectures, analyze their computational efficiency, and summarize key trade-offs.",
        "🔁 **Memory Test**": "What did we discuss about neural networks earlier?",
        "📚 **RL Papers**": "Find recent papers on reinforcement learning, analyze their methodologies, and identify common challenges.",
        "⚖️ **CNN vs Transformers**": "Compare CNNs and Transformers and recommend which is better."
    }
    
    for label, query in quick_queries.items():
        if st.button(f"{label}", use_container_width=True, key=f"btn_{label}"):
            st.session_state.current_query = query
            st.rerun()
    
    st.markdown("---")
    
    # System Stats with clean metrics
    st.markdown("### 📊 **SYSTEM STATISTICS**")
    
    memory_count = len(st.session_state.coordinator.memory_agent.conversation_history)
    conversation_count = len(st.session_state.conversation_history)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("💾 **Memory Items**", memory_count)
    with col2:
        st.metric("💬 **Conversations**", conversation_count)
    
    if st.button("🗑️ **Clear History**", type="secondary", use_container_width=True):
        st.session_state.conversation_history = []
        st.success("History cleared!")
        time.sleep(0.5)
        st.rerun()

# ========== MAIN INTERFACE ==========
# Professional Header with BLUE ROBOT ICON
st.markdown("""
<div style='text-align: center; padding: 30px; background: linear-gradient(135deg, rgba(15, 23, 42, 0.9) 0%, rgba(30, 41, 59, 0.9) 100%); border-radius: 16px; margin-bottom: 30px; border: 1px solid #334155;'>
    <h1 style='margin: 0;'><span class="blue-robot-icon">🤖</span> MULTI-AGENT RESEARCH SYSTEM</h1>
    <p style='color: #cbd5e1; font-size: 18px; margin-top: 10px;'>Intelligent Agent Coordination • Vector Memory • AI Reasoning</p>
    <div style='display: flex; justify-content: center; gap: 20px; margin-top: 15px;'>
        <span style='color: #3b82f6;'>🔍 Research</span>
        <span style='color: #0ea5e9;'>📊 Analysis</span>
        <span style='color: #818cf8;'>💾 Memory</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Agent badges with clean styling
st.markdown("### 🎯 **ACTIVE AGENTS**")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background: rgba(30, 64, 175, 0.1); border-radius: 12px; border: 1px solid #3b82f6;'>
        <div class="agent-badge research-badge">🔍 RESEARCH AGENT</div>
        <p style='color: #cbd5e1; margin-top: 10px; font-size: 14px;'>Knowledge retrieval & information gathering</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background: rgba(12, 74, 110, 0.1); border-radius: 12px; border: 1px solid #0ea5e9;'>
        <div class="agent-badge analysis-badge">📊 ANALYSIS AGENT</div>
        <p style='color: #cbd5e1; margin-top: 10px; font-size: 14px;'>Comparative analysis & recommendations</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background: rgba(55, 48, 163, 0.1); border-radius: 12px; border: 1px solid #818cf8;'>
        <div class="agent-badge memory-badge">💾 MEMORY AGENT</div>
        <p style='color: #cbd5e1; margin-top: 10px; font-size: 14px;'>FAISS vector search & conversation memory</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ========== QUERY INPUT ==========
st.markdown("### 💭 **ASK YOUR RESEARCH QUESTION**")

query = st.text_area(
    " ",
    value=st.session_state.get("current_query", ""),
    height=140,
    placeholder="🚀 **Example**: 'Compare the efficiency of CNNs and Transformers for image classification tasks'",
    key="query_input",
    label_visibility="collapsed"
)

# Action buttons with clean layout
st.markdown("### ⚡ **PROCESSING OPTIONS**")
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🔍 **RESEARCH ONLY**", use_container_width=True):
        if query:
            with st.spinner("🔍 Research Agent searching..."):
                time.sleep(0.3)
                research_result = st.session_state.coordinator.research_agent.research(query)
                st.session_state.last_response = f"**🔍 RESEARCH FINDINGS:**\n\n{research_result.get('content', 'No results found.')}"
                st.session_state.conversation_history.append({
                    "query": query,
                    "type": "research",
                    "response": research_result.get('content', ''),
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                })
                st.rerun()

with col2:
    if st.button("📊 **ANALYZE ONLY**", use_container_width=True):
        if query:
            with st.spinner("📊 Analysis Agent processing..."):
                time.sleep(0.3)
                analysis_result = st.session_state.coordinator.analysis_agent.analyze(
                    {"content": query},
                    query
                )
                st.session_state.last_response = f"**📊 ANALYSIS RESULTS:**\n\n{analysis_result.get('analysis', 'No analysis available.')}"
                st.session_state.conversation_history.append({
                    "query": query,
                    "type": "analysis",
                    "response": analysis_result.get('analysis', ''),
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                })
                st.rerun()

with col3:
    if st.button("🧠 **FULL PROCESSING**", type="primary", use_container_width=True):
        if query:
            with st.spinner("🤝 Coordinating all agents..."):
                response = st.session_state.coordinator.handle_query(query)
                st.session_state.last_response = response
                st.session_state.conversation_history.append({
                    "query": query,
                    "type": "full",
                    "response": response,
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                })
                st.rerun()

with col4:
    if st.button("📝 **CLEAR QUERY**", type="secondary", use_container_width=True):
        st.session_state.current_query = ""
        st.rerun()

st.markdown("---")

# ========== RESPONSE DISPLAY ==========
if 'last_response' in st.session_state and st.session_state.last_response:
    st.markdown("### 📄 **AGENT RESPONSE**")
    
    response_html = st.session_state.last_response.replace('\n', '<br>')
    
    st.markdown(f"""
    <div class="response-box">
        {response_html}
    </div>
    """, unsafe_allow_html=True)
    
    # Agent Trace with clean display
    st.markdown("### 🔍 **AGENT ACTIVITY TRACE**")
    
    trace = st.session_state.coordinator.logger.get_trace()
    if trace:
        for i, entry in enumerate(reversed(trace[-8:]), 1):
            with st.expander(f"**Step {i}:** {entry['agent']} → {entry['action']}", expanded=(i <= 2)):
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.markdown(f"**Agent:** {entry['agent']}")
                with col2:
                    st.code(json.dumps(entry['data'], indent=2)[:200] + "..." if len(json.dumps(entry['data'])) > 200 else json.dumps(entry['data'], indent=2), language="json")
    else:
        st.info("No agent activity trace available.")

    st.markdown("---")

# ========== CONVERSATION HISTORY ==========
if st.session_state.conversation_history:
    st.markdown("### 📜 **CONVERSATION HISTORY**")
    
    for i, item in enumerate(reversed(st.session_state.conversation_history[-5:])):
        with st.expander(f"**Query {len(st.session_state.conversation_history)-i}:** {item['query'][:70]}...", expanded=False):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**Query:** {item['query']}")
            with col2:
                st.markdown(f"**Type:** `{item['type'].upper()}`")
            
            if 'timestamp' in item:
                st.caption(f"🕒 {item['timestamp']}")
            
            preview = item['response'][:400] + "..." if len(item['response']) > 400 else item['response']
            st.markdown(f"<div style='background: rgba(30, 41, 59, 0.5); padding: 15px; border-radius: 8px; border-left: 3px solid #3b82f6;'>{preview}</div>", unsafe_allow_html=True)

# ========== FOOTER ==========
st.markdown("---")
st.markdown("""
<div class="footer">
    <h4 style='color: #e2e8f0; margin-bottom: 10px;'><span class="blue-robot-icon">🤖</span> MULTI-AGENT RESEARCH SYSTEM</h4>
    <p style='margin-bottom: 5px;'>🎓 <strong>Knowledge Representation & Reasoning Assignment</strong></p>
    <p style='margin-bottom: 5px;'>🏛️ Faculty of Computing and AI, Air University, Islamabad</p>
    <p style='margin-bottom: 15px;'>🚀 Powered by Streamlit • FAISS • Sentence-BERT</p>
    <div style='display: flex; justify-content: center; gap: 20px; margin-top: 10px;'>
        <span style='color: #3b82f6;'>🔍 Research</span>
        <span style='color: #0ea5e9;'>📊 Analysis</span>
        <span style='color: #818cf8;'>💾 Memory</span>
        <span style='color: #10b981;'>🎯 Coordinator</span>
    </div>
</div>
""", unsafe_allow_html=True)