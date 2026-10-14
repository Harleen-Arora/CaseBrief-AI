"""
CaseBrief AI — Legal Document Intelligence Workspace
Production Streamlit Application Entry Point.
Updated for robust button navigation & simplified UI.
"""

import os
import streamlit as st
from dotenv import load_dotenv

# Load environment variables early
load_dotenv()

import importlib
import components.ui_helpers as ui_helpers
import components.sidebar as sidebar
import components.overview as overview
import components.document_library as document_library
import components.research_workspace as research_workspace
import components.case_analysis as case_analysis
import components.timeline_view as timeline_view
import components.settings_view as settings_view

# Force live reload of all sub-components on every rerun
importlib.reload(ui_helpers)
importlib.reload(sidebar)
importlib.reload(overview)
importlib.reload(document_library)
importlib.reload(research_workspace)
importlib.reload(case_analysis)
importlib.reload(timeline_view)
importlib.reload(settings_view)

apply_custom_styles = ui_helpers.apply_custom_styles
render_sidebar = sidebar.render_sidebar
render_overview = overview.render_overview
render_document_library = document_library.render_document_library
render_research_workspace = research_workspace.render_research_workspace
render_case_analysis = case_analysis.render_case_analysis
render_timeline_view = timeline_view.render_timeline_view
render_settings_view = settings_view.render_settings_view
from rag_pipeline import FullRAGPipeline


# Streamlit Page Configuration
st.set_page_config(
    page_title="CaseBrief AI — Legal Intelligence",
    page_icon="assets/logo.png",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_resource(show_spinner="Initializing CaseBrief AI Pipeline (loading embeddings & ChromaDB)...")
def get_pipeline() -> FullRAGPipeline:
    """
    Cached singleton factory for FullRAGPipeline.
    Ensures expensive embedding models and ChromaDB clients
    are initialized only once across all rerun cycles.
    """
    return FullRAGPipeline()


def main():
    # Inject refined legal-tech CSS styling tokens
    apply_custom_styles()

    try:
        pipeline = get_pipeline()
    except Exception as exc:
        st.error(f"Critical error initializing RAG Pipeline: {exc}")
        st.info("Ensure ChromaDB vector store and sentence-transformers dependencies are installed correctly.")
        return

    # Render persistent navigation sidebar
    selected_page = render_sidebar(pipeline)

    # Route page view
    # Route page view with support for friendly and legacy names
    if selected_page in ("Overview", "Home"):
        render_overview(pipeline)
    elif selected_page in ("Upload Documents", "Document Library"):
        render_document_library(pipeline)
    elif selected_page in ("Ask & Research", "Legal Research"):
        render_research_workspace(pipeline)
    elif selected_page in ("Case Summary", "Case Analysis"):
        render_case_analysis(pipeline)
    elif selected_page in ("Case Timeline", "Timeline"):
        render_timeline_view(pipeline)
    elif selected_page in ("Settings",):
        render_settings_view(pipeline)
    else:
        render_overview(pipeline)


if __name__ == "__main__":
    main()
