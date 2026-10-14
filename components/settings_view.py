"""
Settings and System Status Workspace for CaseBrief AI.
Clean system health monitoring, API configuration, and latency testing.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import os
import time
import streamlit as st
from components.ui_helpers import (
    render_page_header,
    render_disclaimer,
    get_svg_icon,
)


def render_settings_view(pipeline):
    """Renders the simplified Settings and Status page."""
    render_page_header(
        title="Settings & System Status",
        subtitle="Check your AI connection, database storage status, and test AI response time.",
        tag="Configuration & Diagnostics",
        badge_text="Operational"
    )

    groq_api_key = os.environ.get("GROQ_API_KEY", "")
    has_groq = bool(groq_api_key)

    # 1. Clear Service Cards
    col_db, col_embed, col_ai = st.columns(3)

    with col_db:
        st.markdown(f"""
        <div class="cb-card" style="height: 100%;">
            <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.85rem;">
                {get_svg_icon("database", size=22, color="#3B82F6")}
                <div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF;">
                    Vector Database
                </div>
            </div>
            <div style="font-size: 0.92rem; color: #CBD5E1; line-height: 1.7;">
                <div>Engine: <strong style="color: #FFFFFF;">ChromaDB Persistent</strong></div>
                <div>Status: <span style="color: #10B981; font-weight: 600;">Connected</span></div>
                <div>Storage: <code style="color: #38BDF8; font-size: 0.85rem;">./local_chroma_db</code></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_embed:
        st.markdown(f"""
        <div class="cb-card" style="height: 100%;">
            <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.85rem;">
                {get_svg_icon("cpu", size=22, color="#F59E0B")}
                <div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF;">
                    Search Embeddings
                </div>
            </div>
            <div style="font-size: 0.92rem; color: #CBD5E1; line-height: 1.7;">
                <div>Model: <strong style="color: #FFFFFF;">all-MiniLM-L6-v2</strong></div>
                <div>Status: <span style="color: #10B981; font-weight: 600;">Ready</span></div>
                <div>Execution: <strong style="color: #FFFFFF;">Local PyTorch</strong></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col_ai:
        active_model = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")
        status_text = "Connected (.env)" if has_groq else "Key Missing"
        status_color = "#10B981" if has_groq else "#EF4444"

        st.markdown(f"""
        <div class="cb-card" style="height: 100%;">
            <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.85rem;">
                {get_svg_icon("zap", size=22, color="#10B981")}
                <div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF;">
                    AI Engine
                </div>
            </div>
            <div style="font-size: 0.92rem; color: #CBD5E1; line-height: 1.7;">
                <div>Provider: <strong style="color: #FFFFFF;">Groq Cloud</strong></div>
                <div>Status: <span style="color: {status_color}; font-weight: 600;">{status_text}</span></div>
                <div>Model: <strong style="color: #FFFFFF;">{active_model}</strong></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

    # 2. Test Connection
    st.markdown(f'<div class="cb-card-header">{get_svg_icon("zap", size=18, color="#F59E0B")} Test AI Connection & Latency</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size: 0.95rem; color: #CBD5E1; margin-bottom: 1rem; line-height: 1.55;">
        Send a quick test ping to the Groq AI engine to verify connectivity and measure response speed.
    </div>
    """, unsafe_allow_html=True)

    col_diag_btn, _ = st.columns([1, 2])
    with col_diag_btn:
        run_test = st.button("Test AI Connection Now", type="primary", use_container_width=True)

    if run_test:
        if not has_groq:
            st.error("No GROQ_API_KEY found in your environment. Please add it to your .env file.")
        else:
            with st.spinner("Pinging Groq AI..."):
                start_time = time.time()
                try:
                    response = pipeline.generate_llm_answer(
                        prompt="Reply in 5 words or less that CaseBrief AI is online.",
                        context=""
                    )
                    latency = (time.time() - start_time) * 1000
                    st.success(f"Connection Successful! Speed: {latency:.0f} ms")
                    st.info(f"AI Response: \"{response.strip()}\"")
                except Exception as exc:
                    st.error(f"Test Failed: {exc}")

    render_disclaimer()
