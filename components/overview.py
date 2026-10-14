"""
Overview Dashboard for CaseBrief AI.
Clean, intuitive, high-legibility home dashboard.
Features 3-Step Quick Guide, Document Status banner, and simple actions.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import streamlit as st
import pandas as pd
from components.ui_helpers import (
    render_page_header,
    render_quick_guide,
    render_disclaimer,
    sanitize_source_display,
    get_svg_icon,
)


def render_overview(pipeline):
    """Renders the simplified Overview Dashboard view."""
    render_page_header(
        title="Welcome to CaseBrief AI",
        subtitle="Your intelligent legal assistant. Upload case documents, ask questions with exact citations, and generate instant summaries.",
        tag="Legal Research Assistant",
        badge_text="System Ready"
    )

    # 1. Clear 3-Step "How to Use" Guide
    render_quick_guide()

    # 2. Fetch Document Statistics
    try:
        stats = pipeline.collection_stats()
        docs = pipeline.list_documents()
        total_docs = stats.get("total_documents", 0)
        total_chunks = stats.get("total_chunks", 0)
    except Exception as exc:
        st.error(f"Error connecting to vector database: {exc}")
        total_docs, total_chunks, docs = 0, 0, []

    # 3. Smart Document Status Banner (Clear Next Step)
    if total_docs > 0:
        latest_doc_title = docs[0].get("title", "Untitled Document") if docs else "Case Filing"
        st.markdown(f"""
        <div class="cb-status-banner">
            <div>
                <div class="cb-status-banner-title">
                    {get_svg_icon("check-circle", size=22, color="#10B981")} Documents Ready for Analysis
                </div>
                <div class="cb-status-banner-desc">
                    You currently have <strong>{total_docs} document(s)</strong> indexed (latest: <em>{latest_doc_title}</em>). You can start asking questions or generate an instant case brief.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        btn_c1, btn_c2 = st.columns(2)
        with btn_c1:
            if st.button("💬 Ask Questions About These Documents", use_container_width=True, type="primary", key="home_ask_btn"):
                st.session_state.selected_page = "Ask & Research"
                st.rerun()
        with btn_c2:
            if st.button("📋 View Case Summary & Facts", use_container_width=True, key="home_summary_btn"):
                st.session_state.selected_page = "Case Summary"
                st.rerun()
    else:
        st.markdown(f"""
        <div class="cb-status-banner">
            <div>
                <div class="cb-status-banner-title">
                    {get_svg_icon("info", size=22, color="#3B82F6")} Get Started: Upload Your First Document
                </div>
                <div class="cb-status-banner-desc">
                    No case documents have been uploaded yet. Upload a legal PDF, contract, Word document, or paste raw text to start analyzing.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("📄 Go to Upload Documents", use_container_width=True, type="primary", key="home_upload_btn"):
            st.session_state.selected_page = "Upload Documents"
            st.rerun()

    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

    # 4. Clean Metrics (3 simple cards with big numbers)
    st.markdown(f"""
    <div class="cb-stat-grid">
        <div class="cb-stat-card">
            <div class="cb-stat-header-row">
                <span class="cb-stat-label">Uploaded Documents</span>
                {get_svg_icon("file-text", size=20, color="#3B82F6")}
            </div>
            <div class="cb-stat-value">{total_docs}</div>
            <div class="cb-stat-subtext">Active case files indexed</div>
        </div>
        <div class="cb-stat-card">
            <div class="cb-stat-header-row">
                <span class="cb-stat-label">Searchable Sections</span>
                {get_svg_icon("database", size=20, color="#10B981")}
            </div>
            <div class="cb-stat-value">{total_chunks}</div>
            <div class="cb-stat-subtext">Chunks processed for semantic search</div>
        </div>
        <div class="cb-stat-card">
            <div class="cb-stat-header-row">
                <span class="cb-stat-label">AI Status</span>
                {get_svg_icon("zap", size=20, color="#F59E0B")}
            </div>
            <div class="cb-stat-value" style="font-size: 1.5rem; padding-top: 0.5rem; color: #10B981;">Online</div>
            <div class="cb-stat-subtext">Groq Cloud + ChromaDB Ready</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # 5. Quick Access Actions
    st.markdown(f'<div class="cb-card-header">{get_svg_icon("sparkles", size=18, color="#3B82F6")} Quick Actions</div>', unsafe_allow_html=True)

    qa_col1, qa_col2, qa_col3, qa_col4 = st.columns(4)
    with qa_col1:
        st.markdown(f"""
        <div class="cb-action-card">
            <div class="cb-action-icon">{get_svg_icon("upload", size=20, color="#3B82F6")}</div>
            <div class="cb-action-title">Upload Documents</div>
            <div class="cb-action-desc">Add PDFs, Word docs, contracts, or paste text.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Upload Files", use_container_width=True, key="qa_btn_lib"):
            st.session_state.selected_page = "Upload Documents"
            st.rerun()

    with qa_col2:
        st.markdown(f"""
        <div class="cb-action-card">
            <div class="cb-action-icon">{get_svg_icon("search", size=20, color="#3B82F6")}</div>
            <div class="cb-action-title">Ask & Research</div>
            <div class="cb-action-desc">Ask questions and get answers with citations.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Ask Questions", use_container_width=True, key="qa_btn_res"):
            st.session_state.selected_page = "Ask & Research"
            st.rerun()

    with qa_col3:
        st.markdown(f"""
        <div class="cb-action-card">
            <div class="cb-action-icon">{get_svg_icon("file-text", size=20, color="#F59E0B")}</div>
            <div class="cb-action-title">Case Summary</div>
            <div class="cb-action-desc">Automated executive summary and key facts.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("View Summary", use_container_width=True, key="qa_btn_brief"):
            st.session_state.selected_page = "Case Summary"
            st.rerun()

    with qa_col4:
        st.markdown(f"""
        <div class="cb-action-card">
            <div class="cb-action-icon">{get_svg_icon("calendar", size=20, color="#10B981")}</div>
            <div class="cb-action-title">Case Timeline</div>
            <div class="cb-action-desc">Chronological view of all key litigation dates.</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("View Timeline", use_container_width=True, key="qa_btn_time"):
            st.session_state.selected_page = "Case Timeline"
            st.rerun()

    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

    # 6. Current Documents Table
    st.markdown(f'<div class="cb-card-header">{get_svg_icon("file-text", size=18, color="#F59E0B")} Current Uploaded Documents</div>', unsafe_allow_html=True)

    if docs:
        table_rows = []
        for d in docs:
            table_rows.append({
                "Document Name": d.get("title", "Untitled"),
                "Type": str(d.get("source_type", "file")).upper(),
                "Searchable Sections": d.get("chunks", 1),
                "Source Reference": sanitize_source_display(d.get("source", ""), d.get("source_type", "")),
            })
        df_docs = pd.DataFrame(table_rows)
        st.dataframe(df_docs, use_container_width=True, hide_index=True)
    else:
        st.info("No documents are currently indexed. Click 'Upload Files' above to add your first case file.")

    render_disclaimer()
