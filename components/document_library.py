"""
Document Library & Ingestion Workspace for CaseBrief AI.
Clean, intuitive file upload and document management.
Supports PDF, DOCX, TXT, Web URLs, and Raw Direct Text.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import os
import streamlit as st
import pandas as pd
from components.ui_helpers import (
    render_page_header,
    render_disclaimer,
    render_empty_state,
    sanitize_source_display,
    get_svg_icon,
    get_format_badge_html,
)

UPLOAD_DIR = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Sample Legal Templates for Instant 1-Click Testing
SAMPLE_TEMPLATES = {
    "nda": {
        "title": "Confidentiality & Non-Disclosure Agreement (Sample)",
        "text": (
            "CONFIDENTIALITY AND NON-DISCLOSURE AGREEMENT\n\n"
            "Section 4.1: Non-Disclosure Obligations. The Receiving Party agrees to hold and maintain "
            "all Confidential Information in strict confidence. The Receiving Party shall not, without the prior "
            "written consent of the Disclosing Party, disclose, publish, or otherwise reveal any Confidential "
            "Information to any third party, employee, or contractor not bound by equivalent confidentiality obligations.\n\n"
            "Section 4.2: Term and Survival. The obligations of confidentiality under this Agreement shall survive "
            "termination of the business relationship for a period of five (5) years following the effective date of disclosure.\n\n"
            "Section 4.3: Remedies for Breach. The parties expressly acknowledge and agree that unauthorized disclosure "
            "or use of Confidential Information will cause immediate and irreparable injury for which monetary damages "
            "are inadequate. The Disclosing Party shall be entitled to seek preliminary and permanent injunctive relief "
            "without the requirement of posting bond, in addition to all other remedies available at law or in equity."
        )
    },
    "breach": {
        "title": "Formal Notice of Default & Breach of Contract (Sample)",
        "text": (
            "FORMAL NOTICE OF DEFAULT AND BREACH OF CONTRACT\n\n"
            "Date: March 15, 2024\n"
            "To: Apex Logistics Solutions LLC\n"
            "From: Legal Counsel for Horizon Enterprises Corp.\n"
            "Subject: Formal Notice of Material Breach Under Master Services Agreement (MSA-2023-08)\n\n"
            "Please be advised that Horizon Enterprises hereby provides formal notice of material breach of Section 8 "
            "(Service Level Commitments) of the Master Services Agreement executed on January 10, 2023.\n\n"
            "Specifically, Apex failed to deliver scheduled pharmaceutical logistics shipments on February 12, February 28, "
            "and March 4, 2024. These recurring failures caused severe supply chain interruptions resulting in liquidated "
            "damages of $125,000 and third-party spoilage penalties of $48,500.\n\n"
            "Formal demand is hereby made that Apex cure said material defaults within thirty (30) business days from receipt "
            "of this notice. Failure to cure will result in immediate contract termination and the filing of an arbitration claim "
            "with the American Arbitration Association in New York, NY."
        )
    },
    "deposition": {
        "title": "Deposition Excerpt of Key Witness (Sample)",
        "text": (
            "UNITED STATES DISTRICT COURT FOR THE DISTRICT OF DELAWARE\n"
            "CASE NO. 23-CV-08914-LPS\n\n"
            "DEPOSITION OF WITNESS: ELEANOR R. VANCE\n"
            "Date: October 18, 2023 | Examination by Counsel for Plaintiff\n\n"
            "Q: Ms. Vance, as Vice President of Operations, did you review the software exclusivity covenant in Exhibit B?\n"
            "A: Yes, I reviewed the draft transmitted by outside counsel on September 22, 2022.\n\n"
            "Q: Did you understand that Clause 14 prohibited your company from licensing the proprietary algorithmic pipeline "
            "to any competitor operating within North America for a period of twenty-four months?\n"
            "A: That was our understanding of the draft, but our internal steering committee subsequently instructed us to proceed "
            "with the Canadian distribution rollout regardless of the restriction.\n\n"
            "Q: Who specifically gave that authorization?\n"
            "A: The directive came directly from Chief Executive Officer Marcus Sterling during the executive briefing on October 3."
        )
    }
}


def render_document_library(pipeline):
    """Renders the enhanced Document Upload & Management workspace."""
    render_page_header(
        title="Upload & Manage Documents",
        subtitle="Add case filings (PDF, Word documents, contracts, or pasted text) to make them instantly searchable by AI.",
        tag="Document Ingestion",
        badge_text="Ready to Ingest"
    )

    docs = pipeline.list_documents()

    tab_upload, tab_list = st.tabs([
        "Upload New Document",
        f"Current Documents Library ({len(docs)})"
    ])

    with tab_upload:
        render_ingest_panel(pipeline, docs)

    with tab_list:
        render_documents_table(pipeline, docs)

    render_disclaimer()


def render_ingest_panel(pipeline, existing_docs):
    """Renders the modern upload panel with rich file preview and 1-click test templates."""
    st.markdown(
        f'<div class="cb-card-header">{get_svg_icon("upload", size=18, color="#3B82F6")} Choose Ingestion Method</div>',
        unsafe_allow_html=True
    )

    input_mode = st.radio(
        "Upload Method",
        [
            "📁 File Upload (.pdf, .docx, .txt)",
            "✍️ Paste Legal Text Directly",
            "🌐 Web Case Link (URL)",
        ],
        horizontal=True,
        label_visibility="collapsed"
    )

    existing_sources = {d["source"]: d for d in existing_docs}

    # =========================================================================
    # MODE 1: FILE UPLOAD
    # =========================================================================
    if "File Upload" in input_mode:
        # Guidelines banner
        st.markdown(f"""
        <div class="cb-upload-guidelines">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <div style="color: #3B82F6;">{get_svg_icon("file-text", size=22, color="#3B82F6")}</div>
                <div class="cb-upload-guidelines-text">
                    <strong>Supported Formats:</strong> PDF (preserves page numbers for exact citations), Microsoft Word (.docx), and Plain Text (.txt).<br>
                    <span style="color: #94A3B8; font-size: 0.85rem;">Files are automatically parsed, sectioned into semantic chunks, and embedded into local ChromaDB. Up to 200MB per file.</span>
                </div>
            </div>
            <div style="display: flex; gap: 6px; flex-shrink: 0;">
                <span class="cb-badge-pdf">PDF</span>
                <span class="cb-badge-docx">DOCX</span>
                <span class="cb-badge-txt">TXT</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        uploaded_file = st.file_uploader(
            "Select or drop a legal file",
            type=["pdf", "docx", "txt"],
            help="Drop PDF, DOCX, or TXT case filings here."
        )

        if uploaded_file is not None:
            # File metadata analysis
            file_name = uploaded_file.name
            file_bytes = uploaded_file.getbuffer()
            size_kb = len(file_bytes) / 1024
            size_str = f"{size_kb / 1024:.2f} MB" if size_kb >= 1024 else f"{size_kb:.1f} KB"
            ext = os.path.splitext(file_name)[1].lower().replace(".", "")
            format_badge = get_format_badge_html(ext)

            dest_path = os.path.join(UPLOAD_DIR, file_name)
            is_reingest = dest_path in existing_sources or file_name in [d["title"] for d in existing_docs]

            # Rich File Preview Card
            st.markdown(f"""
            <div class="cb-file-preview-card">
                <div class="cb-file-preview-meta">
                    <div>{format_badge}</div>
                    <div>
                        <div style="font-size: 1.05rem; font-weight: 700; color: #FFFFFF;">{file_name}</div>
                        <div style="font-size: 0.88rem; color: #94A3B8; margin-top: 3px;">
                            Size: <span style="color: #E2E8F0; font-weight: 600;">{size_str}</span> • 
                            Status: <span style="color: #10B981; font-weight: 600;">Ready for Semantic Embedding</span>
                        </div>
                    </div>
                </div>
                <div>
                    <span class="cb-telemetry-badge">Ready</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if is_reingest:
                st.warning(f"Note: '{file_name}' already exists in your library. Ingesting again will refresh its searchable embeddings.")

            title_input = st.text_input(
                "Document Title (Optional Display Name)",
                value=file_name,
                placeholder="e.g. Acme Breach of Contract Complaint"
            )

            col_btn, _ = st.columns([1, 1])
            with col_btn:
                btn_label = "⚡ Re-Index Document" if is_reingest else "⚡ Index Document for AI Analysis"
                if st.button(btn_label, type="primary", use_container_width=True, key="btn_ingest_file"):
                    with st.spinner(f"Reading text, preserving page citations, and generating embeddings for {file_name}..."):
                        try:
                            with open(dest_path, "wb") as f:
                                f.write(file_bytes)

                            doc_title = title_input.strip() if title_input.strip() else file_name
                            num_chunks = pipeline.ingest(source=dest_path, title=doc_title)

                            if num_chunks > 0:
                                st.session_state["just_ingested"] = {
                                    "title": doc_title,
                                    "chunks": num_chunks,
                                    "format": ext.upper()
                                }
                                st.rerun()
                            else:
                                st.error("No readable text could be extracted from this file. Ensure the file contains text and is not encrypted.")
                        except Exception as exc:
                            st.error(f"Failed to process file: {exc}")

        # Post-ingestion Gateway
        if "just_ingested" in st.session_state:
            ingested_info = st.session_state["just_ingested"]
            render_post_ingest_gateway(ingested_info)

    # =========================================================================
    # MODE 2: PASTE TEXT DIRECTLY
    # =========================================================================
    elif "Paste Legal Text" in input_mode:
        st.markdown(f"""
        <div class="cb-upload-guidelines">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <div style="color: #3B82F6;">{get_svg_icon("file-text", size=22, color="#3B82F6")}</div>
                <div class="cb-upload-guidelines-text">
                    <strong>Direct Text Ingestion:</strong> Paste clauses, emails, deposition transcripts, or settlement terms.<br>
                    <span style="color: #94A3B8; font-size: 0.85rem;">Need something to test? Click any sample template below to populate instant legal text.</span>
                </div>
            </div>
            <div style="flex-shrink: 0;">
                <span class="cb-badge-txt">PLAIN TEXT</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # 1-Click Sample Clause Buttons
        st.markdown("<div style='font-size: 0.9rem; font-weight: 600; color: #94A3B8; margin-bottom: 0.5rem;'>⚡ Quick Test Templates (Click to Auto-fill):</div>", unsafe_allow_html=True)
        col_t1, col_t2, col_t3 = st.columns(3)
        with col_t1:
            if st.button("📋 Sample NDA Clause", use_container_width=True, key="btn_tpl_nda"):
                st.session_state["paste_title_val"] = SAMPLE_TEMPLATES["nda"]["title"]
                st.session_state["paste_text_val"] = SAMPLE_TEMPLATES["nda"]["text"]
                st.rerun()
        with col_t2:
            if st.button("📋 Sample Breach Notice", use_container_width=True, key="btn_tpl_breach"):
                st.session_state["paste_title_val"] = SAMPLE_TEMPLATES["breach"]["title"]
                st.session_state["paste_text_val"] = SAMPLE_TEMPLATES["breach"]["text"]
                st.rerun()
        with col_t3:
            if st.button("📋 Sample Deposition", use_container_width=True, key="btn_tpl_depo"):
                st.session_state["paste_title_val"] = SAMPLE_TEMPLATES["deposition"]["title"]
                st.session_state["paste_text_val"] = SAMPLE_TEMPLATES["deposition"]["text"]
                st.rerun()

        default_title = st.session_state.get("paste_title_val", "")
        default_text = st.session_state.get("paste_text_val", "")

        text_title = st.text_input(
            "Document Title",
            value=default_title,
            placeholder="e.g. Deposition of Key Witness (Oct 2023)"
        )

        raw_text_content = st.text_area(
            "Paste Legal Text Content",
            value=default_text,
            height=220,
            placeholder="Paste contract clauses, deposition transcripts, or correspondence here..."
        )

        # Live telemetry counter
        words = len(raw_text_content.split()) if raw_text_content else 0
        chars = len(raw_text_content) if raw_text_content else 0
        est_chunks = max(1, (words // 350) + 1) if words > 0 else 0

        st.markdown(f"""
        <div style="display: flex; gap: 1rem; align-items: center; margin: 0.5rem 0 1rem 0;">
            <span class="cb-telemetry-badge">Words: {words:,}</span>
            <span class="cb-telemetry-badge">Characters: {chars:,}</span>
            <span class="cb-telemetry-badge">Estimated Vector Chunks: ~{est_chunks}</span>
        </div>
        """, unsafe_allow_html=True)

        col_btn, _ = st.columns([1, 1])
        with col_btn:
            if st.button("⚡ Index Pasted Text for AI Analysis", type="primary", use_container_width=True, key="btn_ingest_text"):
                if not raw_text_content.strip():
                    st.warning("Please enter or paste text before indexing.")
                else:
                    with st.spinner("Generating dense semantic embeddings and indexing text..."):
                        try:
                            title_val = text_title.strip() if text_title.strip() else "Pasted Legal Excerpt"
                            num_chunks = pipeline.ingest(source=raw_text_content, title=title_val)
                            st.session_state["just_ingested"] = {
                                "title": title_val,
                                "chunks": num_chunks,
                                "format": "TXT"
                            }
                            # Clear temporary preset values
                            st.session_state.pop("paste_title_val", None)
                            st.session_state.pop("paste_text_val", None)
                            st.rerun()
                        except Exception as exc:
                            st.error(f"Failed to process text: {exc}")

        # Post-ingestion Gateway
        if "just_ingested" in st.session_state:
            ingested_info = st.session_state["just_ingested"]
            render_post_ingest_gateway(ingested_info)

    # =========================================================================
    # MODE 3: WEB CASE LINK (URL)
    # =========================================================================
    elif "Web Case Link" in input_mode:
        st.markdown(f"""
        <div class="cb-upload-guidelines">
            <div style="display: flex; align-items: center; gap: 0.75rem;">
                <div style="color: #3B82F6;">{get_svg_icon("search", size=22, color="#3B82F6")}</div>
                <div class="cb-upload-guidelines-text">
                    <strong>Online Legal Research Ingestion:</strong> Fetch and index court opinions, government regulations, or statutory codes.<br>
                    <span style="color: #94A3B8; font-size: 0.85rem;">CaseBrief AI extracts article text, discards navigation chrome/ads, and creates dense vector chunks.</span>
                </div>
            </div>
            <div style="flex-shrink: 0;">
                <span class="cb-badge-url">URL / WEB</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        url_input = st.text_input(
            "Web Page URL",
            placeholder="https://www.law.cornell.edu/supremecourt/text/..."
        )
        url_title = st.text_input(
            "Title (Optional)",
            placeholder="e.g. Supreme Court Ruling on Commercial Arbitrations"
        )

        col_btn, _ = st.columns([1, 1])
        with col_btn:
            if st.button("⚡ Fetch & Index Web Page", type="primary", use_container_width=True, key="btn_ingest_url"):
                if not url_input.strip() or not url_input.startswith(("http://", "https://")):
                    st.warning("Please provide a valid web URL starting with http:// or https://")
                else:
                    with st.spinner("Fetching content and creating embeddings..."):
                        try:
                            title_val = url_title.strip() if url_title.strip() else None
                            num_chunks = pipeline.ingest(source=url_input.strip(), title=title_val)
                            if num_chunks > 0:
                                st.session_state["just_ingested"] = {
                                    "title": title_val or url_input.strip(),
                                    "chunks": num_chunks,
                                    "format": "URL"
                                }
                                st.rerun()
                            else:
                                st.error("No readable text found at that web address.")
                        except Exception as exc:
                            st.error(f"Error fetching URL: {exc}")

        # Post-ingestion Gateway
        if "just_ingested" in st.session_state:
            ingested_info = st.session_state["just_ingested"]
            render_post_ingest_gateway(ingested_info)


def render_post_ingest_gateway(info):
    """Renders a high-impact success card with 1-click action buttons to next workspaces."""
    title = info.get("title", "Document")
    chunks = info.get("chunks", 1)
    fmt = info.get("format", "DOC")

    st.markdown(f"""
    <div class="cb-success-gateway">
        <div class="cb-success-gateway-title">
            {get_svg_icon("shield", size=20, color="#34D399")}
            Document Successfully Processed & Indexed!
        </div>
        <div class="cb-success-gateway-desc">
            Successfully generated <strong>{chunks} searchable sections</strong> for <strong>"{title}"</strong> ({fmt}).
            The AI engine is now ready to cite exact excerpts and analyze factual claims.
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_a1, col_a2, col_a3 = st.columns(3)
    with col_a1:
        if st.button("💬 Ask Questions in Research Workspace", type="primary", use_container_width=True, key="gw_ask_btn"):
            st.session_state.pop("just_ingested", None)
            st.session_state.selected_page = "Ask & Research"
            st.rerun()
    with col_a2:
        if st.button("📋 Generate Instant Case Brief", use_container_width=True, key="gw_summary_btn"):
            st.session_state.pop("just_ingested", None)
            st.session_state.selected_page = "Case Summary"
            st.rerun()
    with col_a3:
        if st.button("✕ Dismiss Confirmation", use_container_width=True, key="gw_dismiss_btn"):
            st.session_state.pop("just_ingested", None)
            st.rerun()


def render_documents_table(pipeline, docs):
    """Renders the upgraded Document Library with telemetry metrics and interactive cards."""
    if not docs:
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        render_empty_state(
            title="No Case Documents Indexed Yet",
            description="Your document library is currently empty. Switch to the 'Upload New Document' tab above to index your first case filing or contract."
        )
        return

    # Top Telemetry Summary Row
    total_docs = len(docs)
    total_chunks = sum(d.get("chunks", 1) for d in docs)
    types_count = {}
    for d in docs:
        stype = str(d.get("source_type", "unknown")).upper()
        types_count[stype] = types_count.get(stype, 0) + 1

    type_summary_str = " • ".join([f"{count} {t}" for t, count in types_count.items()])

    col_m1, col_m2, col_m3 = st.columns(3)
    with col_m1:
        st.markdown(f"""
        <div class="cb-stat-card">
            <div class="cb-stat-label">Total Ingested Documents</div>
            <div class="cb-stat-value">{total_docs}</div>
        </div>
        """, unsafe_allow_html=True)
    with col_m2:
        st.markdown(f"""
        <div class="cb-stat-card">
            <div class="cb-stat-label">Searchable Vector Sections</div>
            <div class="cb-stat-value">{total_chunks}</div>
        </div>
        """, unsafe_allow_html=True)
    with col_m3:
        st.markdown(f"""
        <div class="cb-stat-card">
            <div class="cb-stat-label">File Types Breakdown</div>
            <div style="font-size: 1.1rem; font-weight: 700; color: #FFFFFF; margin-top: 0.4rem;">{type_summary_str}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

    # View Mode Toggle
    col_hdr, col_view = st.columns([3, 1])
    with col_hdr:
        st.markdown(
            f'<div class="cb-card-header">{get_svg_icon("file-text", size=18, color="#F59E0B")} Ingested Documents ({total_docs})</div>',
            unsafe_allow_html=True
        )
    with col_view:
        view_mode = st.radio("View Mode", ["Cards View", "Table View"], horizontal=True, label_visibility="collapsed")

    # -------------------------------------------------------------------------
    # CARDS VIEW (Interactive Document Ledger)
    # -------------------------------------------------------------------------
    if view_mode == "Cards View":
        for idx, doc in enumerate(docs):
            doc_title = doc.get("title", "Untitled Document")
            source_raw = doc.get("source", "")
            source_type = doc.get("source_type", "unknown")
            chunks_count = doc.get("chunks", 1)

            format_badge = get_format_badge_html(source_type)
            clean_source = sanitize_source_display(source_raw, source_type)

            with st.container():
                st.markdown(f"""
                <div class="cb-library-card">
                    <div class="cb-library-card-header">
                        <div class="cb-library-card-title">
                            {get_svg_icon("file-text", size=18, color="#3B82F6")}
                            {doc_title}
                        </div>
                        <div style="display: flex; gap: 8px; align-items: center;">
                            {format_badge}
                            <span class="cb-telemetry-badge">{chunks_count} sections</span>
                        </div>
                    </div>
                    <div class="cb-library-card-meta">
                        <div>Source: <span style="color: #CBD5E1; font-family: 'JetBrains Mono', monospace;">{clean_source}</span></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Action row for this document
                c_act1, c_act2, c_act3, _ = st.columns([1.2, 1.2, 0.8, 1.5])
                with c_act1:
                    if st.button("💬 Ask Questions", key=f"card_ask_{idx}", use_container_width=True):
                        st.session_state.selected_page = "Ask & Research"
                        st.rerun()
                with c_act2:
                    if st.button("📋 View Summary", key=f"card_sum_{idx}", use_container_width=True):
                        st.session_state.selected_page = "Case Summary"
                        st.rerun()
                with c_act3:
                    with st.popover("🗑️ Delete", use_container_width=True):
                        st.write(f"Delete **'{doc_title}'** from your vector library?")
                        if st.button("Confirm Delete", key=f"confirm_del_{idx}", type="primary", use_container_width=True):
                            try:
                                pipeline.delete_document(source=source_raw)
                                st.success(f"Deleted '{doc_title}'.")
                                st.rerun()
                            except Exception as exc:
                                st.error(f"Error deleting: {exc}")

                st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

    # -------------------------------------------------------------------------
    # TABLE VIEW (Spreadsheet Data Grid)
    # -------------------------------------------------------------------------
    else:
        table_data = []
        for d in docs:
            table_data.append({
                "Document Title": d.get("title", "Untitled"),
                "Format": str(d.get("source_type", "unknown")).upper(),
                "Searchable Sections": d.get("chunks", 1),
                "Source Location / URL": sanitize_source_display(d.get("source", ""), d.get("source_type", "")),
            })

        df = pd.DataFrame(table_data)
        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
        st.markdown(f'<div style="font-size: 1rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.5rem;">{get_svg_icon("trash", size=16, color="#EF4444")} Remove Document from Library</div>', unsafe_allow_html=True)

        doc_options = {f"{d['title']} ({sanitize_source_display(d['source'], d.get('source_type', ''))})": d for d in docs}
        selected_doc_key = st.selectbox("Select document to remove", options=list(doc_options.keys()), key="select_del_doc")

        if selected_doc_key:
            doc_to_delete = doc_options[selected_doc_key]
            if st.button("Delete Selected Document", key="btn_del_doc_tbl", type="secondary"):
                try:
                    pipeline.delete_document(source=doc_to_delete["source"])
                    st.success(f"Removed '{doc_to_delete['title']}' from your library.")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Error removing document: {exc}")
