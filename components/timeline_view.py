"""
Case Timeline & Key Dates Workspace for CaseBrief AI.
Clean chronological event tracking and deadline discovery.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import json
import csv
import io
import streamlit as st
from components.ui_helpers import (
    render_page_header,
    render_disclaimer,
    render_empty_state,
    sanitize_source_display,
    get_svg_icon,
)


def _normalize_event(ev):
    if hasattr(ev, "model_dump"):
        return ev.model_dump()
    if hasattr(ev, "dict"):
        return ev.dict()
    if isinstance(ev, dict):
        return ev
    return {
        "date": getattr(ev, "date", "Undated Milestone"),
        "event": getattr(ev, "event", ""),
        "confidence": getattr(ev, "confidence", "medium"),
        "document": getattr(ev, "document", "Record Filing"),
    }


def render_timeline_view(pipeline):
    """Renders the simplified Case Timeline view."""
    render_page_header(
        title="Case Timeline & Key Dates",
        subtitle="Track chronological events, contract milestones, notice deadlines, and defaults across all case documents.",
        tag="Chronological Tracking",
        badge_text="Ready"
    )

    stats = pipeline.collection_stats()
    if stats.get("total_documents", 0) == 0:
        clicked = render_empty_state(
            title="No Documents Uploaded Yet",
            description="Upload at least one case file before generating an event timeline.",
            action_label="Upload a Document",
            action_key="timeline_empty_btn"
        )
        if clicked:
            st.session_state.selected_page = "Upload Documents"
            st.rerun()
        return

    # Trigger Timeline Generation
    if "timeline_events" not in st.session_state:
        st.session_state.timeline_events = None

    col_btn, _ = st.columns([1, 2])
    with col_btn:
        if st.button("Generate Case Timeline", type="primary", use_container_width=True):
            with st.spinner("Extracting dates and chronological events from documents..."):
                try:
                    events = pipeline.generate_case_timeline()
                    st.session_state.timeline_events = [_normalize_event(e) for e in events]
                except Exception as exc:
                    st.error(f"Error generating timeline: {exc}")

    raw_events = st.session_state.timeline_events
    events = [_normalize_event(e) for e in raw_events] if raw_events is not None else None

    if events is None:
        st.info("Click 'Generate Case Timeline' above to automatically extract dates and events.")
        render_disclaimer()
        return

    if not events:
        st.warning("No specific chronological dates were found in your currently uploaded files.")
        render_disclaimer()
        return

    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

    # Search & Filtering
    col_filter_text, col_doc_filter, col_sort = st.columns([2, 2, 1])
    with col_filter_text:
        search_kw = st.text_input("Search events", placeholder="Filter by date or keywords...", label_visibility="collapsed")
    with col_doc_filter:
        doc_sources = sorted(list({e.get("document", "Unknown") for e in events}))
        selected_doc = st.selectbox("Filter by document", ["All Documents"] + doc_sources, label_visibility="collapsed")
    with col_sort:
        sort_order = st.selectbox("Sort order", ["Oldest First", "Newest First"], label_visibility="collapsed")

    filtered_events = list(events)
    if search_kw:
        kw = search_kw.strip().lower()
        filtered_events = [e for e in filtered_events if kw in e.get("date", "").lower() or kw in e.get("event", "").lower()]

    if selected_doc != "All Documents":
        filtered_events = [e for e in filtered_events if e.get("document") == selected_doc]

    if sort_order == "Newest First":
        filtered_events.reverse()

    st.markdown(f"<div style='font-size: 0.95rem; font-weight: 600; color: #94A3B8; margin-bottom: 1rem;'>Showing {len(filtered_events)} event(s)</div>", unsafe_allow_html=True)

    # Export Buttons
    col_exp_csv, col_exp_json, _ = st.columns([1, 1, 2])
    with col_exp_csv:
        csv_buffer = io.StringIO()
        writer = csv.DictWriter(csv_buffer, fieldnames=["date", "event", "confidence", "document"])
        writer.writeheader()
        for ev in filtered_events:
            writer.writerow({
                "date": ev.get("date", ""),
                "event": ev.get("event", ""),
                "confidence": ev.get("confidence", ""),
                "document": ev.get("document", "")
            })
        st.download_button(
            label="Download as CSV",
            data=csv_buffer.getvalue(),
            file_name="case_timeline.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col_exp_json:
        st.download_button(
            label="Download as JSON",
            data=json.dumps(filtered_events, indent=2),
            file_name="case_timeline.json",
            mime="application/json",
            use_container_width=True
        )

    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

    # Render Vertical Timeline
    st.markdown('<div style="position: relative; margin-top: 1rem;">', unsafe_allow_html=True)
    for ev in filtered_events:
        date_str = ev.get("date", "Date Not Specified")
        event_str = ev.get("event", "")
        doc_src = sanitize_source_display(ev.get("document", "Document"))

        st.markdown(f"""
        <div class="cb-timeline-node">
            <div class="cb-timeline-dot"></div>
            <div class="cb-timeline-card">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
                    <span class="cb-timeline-date">{get_svg_icon("calendar", size=15, color="#3B82F6")} {date_str}</span>
                    <span style="font-size: 0.82rem; color: #94A3B8; background: #1C2740; padding: 2px 8px; border-radius: 4px;">{doc_src}</span>
                </div>
                <div class="cb-timeline-event">
                    {event_str}
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
    render_disclaimer()
