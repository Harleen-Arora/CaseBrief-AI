"""
Sidebar Navigation Component for CaseBrief AI.
Clean, intuitive, high-legibility navigation with comfortable font sizes.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import os
import streamlit as st
from components.ui_helpers import get_svg_icon


def render_sidebar(pipeline) -> str:
    """Renders the persistent sidebar and returns the selected page name."""
    with st.sidebar:
        # Clean Brand Header
        scale_svg = get_svg_icon("scale", size=22, color="#F59E0B")
        st.markdown(f"""
        <div style="padding: 0.5rem 0 1.25rem 0; border-bottom: 1px solid #253350; margin-bottom: 1.25rem;">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <div style="width: 42px; height: 42px; border-radius: 10px; background: rgba(245, 158, 11, 0.12); border: 1px solid rgba(245, 158, 11, 0.25); display: flex; align-items: center; justify-content: center; flex-shrink: 0;">
                    {scale_svg}
                </div>
                <div>
                    <div style="font-size: 1.2rem; font-weight: 800; color: #FFFFFF; line-height: 1.15;">
                        CaseBrief AI
                    </div>
                    <div style="font-size: 0.85rem; color: #F59E0B; font-weight: 600; letter-spacing: 0.04em;">
                        Legal Assistant
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Clear Navigation Section Title
        st.markdown("""
        <div style="font-size: 0.8rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: #94A3B8; margin-bottom: 0.75rem;">
            WORKSPACE NAVIGATION
        </div>
        """, unsafe_allow_html=True)

        pages = [
            "Overview",
            "Upload Documents",
            "Ask & Research",
            "Case Summary",
            "Case Timeline",
            "Settings",
        ]

        # Handle legacy page names for backward-compatibility
        legacy_map = {
            "Document Library": "Upload Documents",
            "Legal Research": "Ask & Research",
            "Case Analysis": "Case Summary",
            "Timeline": "Case Timeline",
            "Home": "Overview",
        }
        if "selected_page" not in st.session_state:
            st.session_state.selected_page = "Overview"
        elif st.session_state.selected_page in legacy_map:
            st.session_state.selected_page = legacy_map[st.session_state.selected_page]

        # Render each navigation item as a reliable, highly responsive button
        for page_name in pages:
            is_active = (st.session_state.selected_page == page_name)
            btn_type = "primary" if is_active else "secondary"
            btn_label = f"▸  {page_name}" if is_active else f"   {page_name}"
            if st.button(
                btn_label,
                key=f"nav_btn_{page_name}",
                type=btn_type,
                use_container_width=True
            ):
                st.session_state.selected_page = page_name
                st.rerun()

        st.markdown("<hr style='border-color: #253350; margin: 1.25rem 0;'>", unsafe_allow_html=True)

        # Collection Status - Clear and Simple
        try:
            stats = pipeline.collection_stats()
            doc_count = stats.get("total_documents", 0)
            chunk_count = stats.get("total_chunks", 0)
        except Exception:
            doc_count = 0
            chunk_count = 0

        st.markdown(f"""
        <div style="background-color: #141D2F; border-radius: 10px; padding: 1rem 1.15rem; border: 1px solid #253350; margin-bottom: 1rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                <span style="font-size: 0.9rem; color: #CBD5E1;">Uploaded Documents</span>
                <span style="font-weight: 700; font-size: 1.1rem; color: #FFFFFF;">{doc_count}</span>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span style="font-size: 0.9rem; color: #CBD5E1;">Indexed Sections</span>
                <span style="font-weight: 700; font-size: 1.1rem; color: #3B82F6;">{chunk_count}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Big, Obvious Upload Button
        if st.button("+ Upload New File", use_container_width=True, key="sidebar_add_doc", type="secondary"):
            st.session_state.selected_page = "Upload Documents"
            st.rerun()

        st.markdown("<hr style='border-color: #253350; margin: 1.25rem 0;'>", unsafe_allow_html=True)

        # Simple System Status
        has_groq = bool(os.environ.get("GROQ_API_KEY"))
        pulse = '<span class="cb-pulse-dot" style="margin-right: 6px;"></span>' if has_groq else '<span style="display:inline-block; width:9px; height:9px; border-radius:50%; background:#EF4444; margin-right:6px;"></span>'
        status_text = "AI Engine: Ready" if has_groq else "AI Key: Missing"
        status_color = "#10B981" if has_groq else "#EF4444"

        st.markdown(f"""
        <div style="font-size: 0.88rem; color: #94A3B8; line-height: 1.7;">
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 0.35rem;">
                <span>AI Assistant:</span>
                <span style="color: {status_color}; font-weight: 600; display: inline-flex; align-items: center;">
                    {pulse} {status_text}
                </span>
            </div>
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <span>Search Store:</span>
                <span style="color: #10B981; font-weight: 600;">Connected</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    return st.session_state.selected_page
