"""
Case Summary & Key Facts Workspace for CaseBrief AI.
Clean executive briefs, extracted legal entities, and claims analysis.
High-Contrast Dark Theme with 100% Pure Scalable SVG Vector Icons.
"""

import datetime
import streamlit as st
from components.ui_helpers import (
    render_page_header,
    render_disclaimer,
    render_empty_state,
    get_svg_icon,
)


def render_case_analysis(pipeline):
    """Renders the enhanced Case Summary & Key Facts workspace."""
    render_page_header(
        title="Case Summary & Key Facts",
        subtitle="Review an automated executive summary, key parties, critical dates, and claims across your case documents.",
        tag="Case Intelligence",
        badge_text="Ready"
    )

    stats = pipeline.collection_stats()
    if stats.get("total_documents", 0) == 0:
        clicked = render_empty_state(
            title="No Documents Uploaded Yet",
            description="Upload at least one case document before generating summaries or extracting key parties.",
            action_label="Upload a Document",
            action_key="case_analysis_empty_btn"
        )
        if clicked:
            st.session_state.selected_page = "Upload Documents"
            st.rerun()
        return

    tab_summary, tab_entities, tab_arguments = st.tabs([
        "Executive Summary",
        "Key Parties & Facts",
        "Claims & Defenses"
    ])

    with tab_summary:
        render_summary_brief_tab(pipeline)

    with tab_entities:
        render_entities_tab(pipeline)

    with tab_arguments:
        render_arguments_tab(pipeline)

    render_disclaimer()


def render_summary_brief_tab(pipeline):
    """Renders the Case Brief Summary generator tab with high contrast."""
    st.markdown(
        f'<div class="cb-card-header">{get_svg_icon("file-text", size=18, color="#3B82F6")} Automated Executive Case Summary</div>',
        unsafe_allow_html=True
    )
    st.markdown("""
    <div style="font-size: 0.95rem; color: #CBD5E1; margin-bottom: 1.25rem; line-height: 1.55;">
        Synthesize an all-in-one brief covering the dispute background, material facts, procedural posture, party claims, and requested remedies.
    </div>
    """, unsafe_allow_html=True)

    if "case_summary_text" not in st.session_state:
        st.session_state.case_summary_text = None

    col_btn, _ = st.columns([1, 2])
    with col_btn:
        if st.button("⚡ Generate Executive Summary", type="primary", use_container_width=True, key="btn_gen_summary"):
            with st.spinner("Analyzing case filings and compiling executive brief..."):
                try:
                    summary = pipeline.generate_case_summary()
                    st.session_state.case_summary_text = summary
                except Exception as exc:
                    st.error(f"Error compiling summary: {exc}")

    if st.session_state.case_summary_text:
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #253350; padding-bottom: 0.75rem; margin-bottom: 1.25rem;">
                <div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF; display: flex; align-items: center; gap: 0.5rem;">
                    {get_svg_icon("file-text", size=18, color="#3B82F6")}
                    Executive Legal Brief
                </div>
                <span class="cb-badge-pdf" style="background: rgba(59, 130, 246, 0.15); color: #60A5FA; border-color: rgba(59, 130, 246, 0.3);">
                    Synthesized from Ingested Filings
                </span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(st.session_state.case_summary_text)

        c_exp1, c_exp2, _ = st.columns([1, 1, 2])
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        with c_exp1:
            st.download_button(
                label="Download as Markdown (.md)",
                data=st.session_state.case_summary_text,
                file_name=f"case_summary_{timestamp}.md",
                mime="text/markdown",
                use_container_width=True
            )
        with c_exp2:
            st.download_button(
                label="Download as Text (.txt)",
                data=st.session_state.case_summary_text,
                file_name=f"case_summary_{timestamp}.txt",
                mime="text/plain",
                use_container_width=True
            )


def render_entities_tab(pipeline):
    """Renders extracted entities organized with vivid, high-contrast category badges."""
    st.markdown(
        f'<div class="cb-card-header">{get_svg_icon("users", size=18, color="#F59E0B")} Key Parties, Companies & Details</div>',
        unsafe_allow_html=True
    )
    st.markdown("""
    <div style="font-size: 0.95rem; color: #CBD5E1; margin-bottom: 1.25rem; line-height: 1.55;">
        Entities extracted automatically from your uploaded files, categorized for fast cross-referencing.
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("Extracting entities from case filings..."):
        try:
            if hasattr(pipeline, "extract_case_entities"):
                entities = pipeline.extract_case_entities()
            else:
                entities = pipeline.extract_entities()
        except Exception as exc:
            st.error(f"Failed to extract entities: {exc}")
            entities = {}

    has_any_entities = any(len(v) > 0 for v in entities.values()) if entities else False
    if not has_any_entities:
        st.info("No key entities found yet. Upload more document pages or click 'Generate Executive Summary' in the first tab.")
        return

    category_configs = {
        "parties": ("Key Parties & Litigants", "users", "#3B82F6", "#172554", "#60A5FA", "#FFFFFF"),
        "organizations": ("Companies & Organizations", "building", "#38BDF8", "#082F49", "#38BDF8", "#FFFFFF"),
        "people": ("Individuals & Witnesses", "users", "#F59E0B", "#451A03", "#F59E0B", "#FFFFFF"),
        "dates": ("Key Dates Mentioned", "calendar", "#10B981", "#064E3B", "#10B981", "#A7F3D0"),
        "monetary_amounts": ("Financial Amounts & Damages", "dollar-sign", "#FCD34D", "#451A03", "#F59E0B", "#FEF3C7"),
        "locations": ("Locations & Venues", "map-pin", "#A78BFA", "#2E1065", "#A78BFA", "#FFFFFF"),
        "agreements": ("Contracts & Agreements", "file-text", "#818CF8", "#1E1B4B", "#818CF8", "#FFFFFF"),
    }

    search_filter = st.text_input("Filter entities", placeholder="Type name or keyword to filter...", label_visibility="collapsed")
    filter_term = search_filter.strip().lower() if search_filter else ""

    for key, (label, icon_name, icon_color, bg_pill, border_pill, text_pill) in category_configs.items():
        items = entities.get(key, [])
        if filter_term:
            items = [it for it in items if filter_term in it.lower()]

        if items:
            cat_icon = get_svg_icon(icon_name, size=18, color=icon_color)
            st.markdown(f"""
            <div style="margin-top: 1.5rem; margin-bottom: 0.65rem; display: flex; align-items: center; gap: 0.5rem;">
                {cat_icon}
                <span style="font-size: 1.05rem; font-weight: 700; color: #FFFFFF;">
                    {label}
                </span>
                <span class="cb-telemetry-badge" style="font-size: 0.78rem;">{len(items)} found</span>
            </div>
            """, unsafe_allow_html=True)

            tags_html = "".join([
                f'<span style="display:inline-block; background:{bg_pill}; border:1px solid {border_pill}; color:{text_pill}; padding:6px 14px; border-radius:6px; margin:4px 6px 4px 0; font-size:0.92rem; font-weight:600; letter-spacing:0.02em;">{it}</span>'
                for it in sorted(items)
            ])
            st.markdown(f"<div>{tags_html}</div>", unsafe_allow_html=True)


def render_arguments_tab(pipeline):
    """Renders Claims and Defenses analysis tool with high contrast, angle cards, and state persistence."""
    st.markdown(
        f'<div class="cb-card-header">{get_svg_icon("scale", size=18, color="#3B82F6")} Compare Claims & Defenses</div>',
        unsafe_allow_html=True
    )
    st.markdown("""
    <div style="font-size: 0.95rem; color: #CBD5E1; margin-bottom: 1.25rem; line-height: 1.55;">
        Evaluate opposing legal positions, alleged breaches, and defenses across indexed filings.
    </div>
    """, unsafe_allow_html=True)

    angle_descriptions = {
        "Plaintiff Allegations & Claims": {
            "icon": "file-text",
            "color": "#3B82F6",
            "desc": "Examines specific causes of action, breaches of contract, statutory violations, and damages asserted by the plaintiff.",
            "prompt": "What specific claims, causes of action, breaches of contract, and damages are alleged by the plaintiff? Present a structured analysis detailing each claim, supporting evidence cited in the filings, and the exact dollar amount of damages requested."
        },
        "Defendant Defenses & Denials": {
            "icon": "shield",
            "color": "#F59E0B",
            "desc": "Analyzes the defendant's formal denials, affirmative defenses, legal justifications, and disputed damage calculations.",
            "prompt": "What defenses, denials, excuses, or legal justifications does the defendant assert? Present a structured table of defendant's stated assertions versus evidence in filings, and explicitly detail what is disputed or absent from the evidence."
        },
        "Disputed Facts & Missing Evidence": {
            "icon": "search",
            "color": "#10B981",
            "desc": "Pinpoints material factual contradictions between filings, evidentiary gaps, and unsubstantiated allegations.",
            "prompt": "What core material facts are disputed between the parties? What crucial evidentiary proof appears missing or unverified in the current case record?"
        }
    }

    st.markdown("<div style='font-size: 0.95rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.5rem;'>Choose an Analysis Angle:</div>", unsafe_allow_html=True)

    arg_mode = st.radio(
        "Choose an analysis angle:",
        list(angle_descriptions.keys()),
        horizontal=True,
        label_visibility="collapsed"
    )

    active_config = angle_descriptions[arg_mode]

    # High-contrast angle guidance banner
    st.markdown(f"""
    <div style="background: #111A2C; border: 1px solid #233554; border-left: 4px solid {active_config['color']}; border-radius: 8px; padding: 0.85rem 1.2rem; margin: 0.75rem 0 1.25rem 0; display: flex; align-items: center; gap: 0.75rem;">
        <div>{get_svg_icon(active_config['icon'], size=20, color=active_config['color'])}</div>
        <div style="font-size: 0.92rem; color: #E2E8F0; line-height: 1.5;">
            <strong style="color: #FFFFFF;">Selected Perspective:</strong> {active_config['desc']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # State cache for analysis results so they persist cleanly across interactions
    if "claims_analysis_cache" not in st.session_state:
        st.session_state.claims_analysis_cache = {}

    col_btn, _ = st.columns([1, 2])
    with col_btn:
        btn_label = f"⚡ Run {arg_mode.split()[0]} Analysis"
        if st.button(btn_label, type="primary", use_container_width=True, key=f"btn_run_{arg_mode}"):
            with st.spinner(f"Analyzing {arg_mode} across all filings..."):
                try:
                    res = pipeline.ask(question=active_config["prompt"], top_k=6)
                    st.session_state.claims_analysis_cache[arg_mode] = res.get("answer", "No findings returned.")
                except Exception as exc:
                    st.error(f"Analysis error: {exc}")

    # Display cached result if available
    if arg_mode in st.session_state.claims_analysis_cache:
        cached_result = st.session_state.claims_analysis_cache[arg_mode]

        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

        with st.container(border=True):
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #253350; padding-bottom: 0.75rem; margin-bottom: 1.25rem;">
                <div style="font-size: 1.15rem; font-weight: 700; color: #FFFFFF; display: flex; align-items: center; gap: 0.6rem;">
                    {get_svg_icon("scale", size=20, color=active_config['color'])}
                    <span>{arg_mode}</span>
                </div>
                <span class="cb-telemetry-badge" style="color: #38BDF8; border-color: rgba(56, 189, 248, 0.4);">
                    Verified Against Ingested Filings
                </span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(cached_result)

        # Download row
        c_dl1, c_dl2, _ = st.columns([1, 1, 2])
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = arg_mode.lower().replace(" ", "_").replace("&", "and")
        with c_dl1:
            st.download_button(
                label="Download Analysis (.md)",
                data=cached_result,
                file_name=f"{safe_name}_{timestamp}.md",
                mime="text/markdown",
                use_container_width=True,
                key=f"dl_md_{safe_name}"
            )
        with c_dl2:
            st.download_button(
                label="Download Analysis (.txt)",
                data=cached_result,
                file_name=f"{safe_name}_{timestamp}.txt",
                mime="text/plain",
                use_container_width=True,
                key=f"dl_txt_{safe_name}"
            )
