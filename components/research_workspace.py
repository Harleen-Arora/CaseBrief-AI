"""
Legal Research & Q&A Workspace for CaseBrief AI.
Clean, intuitive question answering with verified page citations.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import datetime
import html
import streamlit as st
from components.ui_helpers import (
    render_page_header,
    render_disclaimer,
    render_empty_state,
    sanitize_source_display,
    get_svg_icon,
)


def render_research_workspace(pipeline):
    """Renders the simplified Ask & Research workspace."""
    render_page_header(
        title="Ask & Research",
        subtitle="Ask any question about your uploaded case files. The AI searches your documents and provides verified answers with direct citations.",
        tag="AI Legal Q&A",
        badge_text="Ready to Answer"
    )

    stats = pipeline.collection_stats()
    if stats.get("total_documents", 0) == 0:
        clicked = render_empty_state(
            title="No Documents Uploaded Yet",
            description="You need to upload at least one case file or paste text before asking questions. Click below to add your first document.",
            action_label="Upload a Document",
            action_key="research_empty_ingest_btn"
        )
        if clicked:
            st.session_state.selected_page = "Upload Documents"
            st.rerun()
        return

    # Initialize research session state
    if "research_history" not in st.session_state:
        st.session_state.research_history = []
    if "current_research" not in st.session_state:
        st.session_state.current_research = None
    if "research_query_text" not in st.session_state:
        st.session_state.research_query_text = ""

    # Suggested Questions (Plain English & Obvious)
    st.markdown(f'<div style="font-size: 0.95rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.6rem;">{get_svg_icon("search", size=16, color="#3B82F6")} Suggested Questions:</div>', unsafe_allow_html=True)

    chip_cols = st.columns(4)
    with chip_cols[0]:
        if st.button("What are the main claims?", use_container_width=True):
            st.session_state.research_query_text = "What are the main claims, allegations, and legal arguments asserted in this document?"
            st.rerun()
    with chip_cols[1]:
        if st.button("Who are the parties involved?", use_container_width=True):
            st.session_state.research_query_text = "Who are the primary parties, plaintiffs, defendants, and entities named in this document?"
            st.rerun()
    with chip_cols[2]:
        if st.button("What are the key dates?", use_container_width=True):
            st.session_state.research_query_text = "What are all the key dates, deadlines, and milestones mentioned in this case?"
            st.rerun()
    with chip_cols[3]:
        if st.button("What damages are sought?", use_container_width=True):
            st.session_state.research_query_text = "What damages, monetary amounts, or remedies are being requested?"
            st.rerun()

    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

    # Input Box
    query_input = st.text_area(
        "Type your question:",
        value=st.session_state.research_query_text,
        height=100,
        placeholder="e.g. Did the plaintiff sign the non-disclosure agreement? What breach of contract occurred?",
    )

    btn_col, clear_col = st.columns([3, 1])
    with btn_col:
        submit_search = st.button("Search Documents & Answer", type="primary", use_container_width=True)
    with clear_col:
        if st.button("Clear Question", use_container_width=True):
            st.session_state.research_query_text = ""
            st.rerun()

    # Query Execution
    if submit_search and query_input.strip():
        st.session_state.research_query_text = query_input.strip()
        with st.spinner("Searching case documents and generating verified answer..."):
            try:
                result = pipeline.ask(question=query_input.strip(), top_k=6)
                result["timestamp"] = datetime.datetime.now().strftime("%I:%M %p")
                st.session_state.current_research = result
                st.session_state.research_history.insert(0, result)
            except Exception as exc:
                st.error(f"Error analyzing document: {exc}")

    # Display Current Result
    if st.session_state.current_research:
        res = st.session_state.current_research
        st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

        col_left, col_right = st.columns([3, 2], gap="large")

        with col_left:
            st.markdown(f'<div class="cb-card-header">{get_svg_icon("sparkles", size=20, color="#3B82F6")} Answer</div>', unsafe_allow_html=True)

            status = res.get("status", "success")
            if status == "blocked":
                st.warning(res.get("answer", "Query blocked."))
            else:
                answer_content = res.get("answer", "")
                with st.container(border=True):
                    st.markdown(answer_content)

                st.download_button(
                    "Download Answer (.txt)",
                    data=f"Question: {res.get('question')}\n\nAnswer:\n{answer_content}\n",
                    file_name="casebrief_answer.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

        with col_right:
            citations = res.get("citations", [])
            st.markdown(f'<div class="cb-card-header">{get_svg_icon("book-open", size=20, color="#F59E0B")} Verified Source Quotes ({len(citations)})</div>', unsafe_allow_html=True)

            if citations:
                for idx, cit in enumerate(citations, start=1):
                    doc_title = html.escape(str(cit.get("title", "Document")))
                    page_num = cit.get("page_number")
                    page_badge = f"Page {page_num}" if page_num is not None else "Text Chunk"
                    excerpt_text = html.escape(str(cit.get("chunk_text", cit.get("source", ""))))

                    st.markdown(f"""
                    <div class="cb-citation-item">
                        <div class="cb-citation-title-row">
                            <span class="cb-citation-source">{doc_title}</span>
                            <span class="cb-citation-badge">{page_badge}</span>
                        </div>
                        <div class="cb-citation-excerpt">
                            "{excerpt_text}"
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No specific text passages were cited for this general answer.")

    # Prior Questions in this Session
    if len(st.session_state.research_history) > 1:
        st.markdown("<div style='height: 2rem;'></div>", unsafe_allow_html=True)
        with st.expander("Previous Questions Asked This Session"):
            for prev in st.session_state.research_history[1:]:
                st.markdown(f"**Q:** {prev.get('question')} *(at {prev.get('timestamp')})*")
                st.markdown(f"**A:** {prev.get('answer')[:250]}...")
                st.divider()

    render_disclaimer()
