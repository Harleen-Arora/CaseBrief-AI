"""
CaseBrief AI — Simplified Design System, SVG Vector Icon Engine, and UI Helpers.
Clean, modern, high-contrast Slate theme with comfortable font sizes.
100% Zero Emojis — Pure Scalable SVG Vector Icons.
"""

import os
import streamlit as st


# ==============================================================================
# PURE SVG ICON ENGINE (Crisp, High-Legibility Vector Icons)
# ==============================================================================

SVG_ICONS = {
    "scale": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h18"/></svg>""",
    "gavel": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="m14 13-7.5 7.5a2.12 2.12 0 1 1-3-3L11 10"/><path d="m16 16 6-6"/><path d="m8 8 6-6"/><path d="m9 7 8 8"/><path d="m21 11-8-8"/></svg>""",
    "file-text": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>""",
    "book-open": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>""",
    "search": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>""",
    "crosshair": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><circle cx="12" cy="12" r="10"/><line x1="22" x2="18" y1="12" y2="12"/><line x1="6" x2="2" y1="12" y2="12"/><line x1="12" x2="12" y1="6" y2="2"/><line x1="12" x2="12" y1="22" y2="18"/></svg>""",
    "sparkles": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3Z"/></svg>""",
    "shield": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>""",
    "clock": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>""",
    "calendar": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><rect width="18" height="18" x="3" y="4" rx="2" ry="2"/><line x1="16" x2="16" y1="2" y2="6"/><line x1="8" x2="8" y1="2" y2="6"/><line x1="3" x2="21" y1="10" y2="10"/></svg>""",
    "database": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/><path d="M3 12c0 1.66 4 3 9 3s9-1.34 9-3"/></svg>""",
    "cpu": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9" rx="1"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>""",
    "upload": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" x2="12" y1="3" y2="15"/></svg>""",
    "download": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/></svg>""",
    "trash": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M3 6h18"/><path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6"/><path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2"/></svg>""",
    "check-circle": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>""",
    "info": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>""",
    "zap": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>""",
    "users": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>""",
    "dollar-sign": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><line x1="12" x2="12" y1="2" y2="22"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>""",
    "tag": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M12 2H2v10l9.29 9.29c.94.94 2.48.94 3.42 0l6.58-6.58c.94-.94.94-2.48 0-3.42L12 2Z"/><circle cx="7" cy="7" r=".5"/></svg>""",
    "arrow-right": """<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="{extra}"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>""",
}


def get_svg_icon(name: str, size: int = 18, color: str = "currentColor", extra_classes: str = "") -> str:
    """Returns an inline SVG icon string. 100% vector-sharp and zero emojis."""
    template = SVG_ICONS.get(name, SVG_ICONS["file-text"])
    return template.format(size=size, color=color, extra=extra_classes)


# ==============================================================================
# CLEAN, COMFORTABLE & READABLE DESIGN SYSTEM CSS
# ==============================================================================

def apply_custom_styles():
    """Injects high-legibility, calm Slate dark styling with comfortable font sizes."""
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap');

    :root {
        --cb-bg-base: #0B0F19;
        --cb-bg-canvas: #0B0F19;
        --cb-bg-surface: #141D2F;
        --cb-bg-elevated: #1C2740;
        --cb-border-subtle: #253350;
        --cb-border-light: #35476D;
        --cb-border-focus: #3B82F6;
        --cb-primary: #3B82F6;
        --cb-primary-hover: #2563EB;
        --cb-accent-gold: #F59E0B;
        --cb-accent-green: #10B981;
        --cb-text-primary: #FFFFFF;
        --cb-text-secondary: #CBD5E1;
        --cb-text-muted: #94A3B8;
        --cb-font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Overall App Canvas */
    .stApp {
        background-color: var(--cb-bg-canvas) !important;
        background-image: none !important;
        color: var(--cb-text-primary) !important;
        font-family: var(--cb-font-family) !important;
        font-size: 15px !important;
    }

    .main .block-container {
        padding-top: 2rem !important;
        padding-bottom: 5rem !important;
        max-width: 1140px !important;
    }

    /* Streamlit Chrome & Top Header */
    header[data-testid="stHeader"] {
        background-color: #0B0F19 !important;
        border-bottom: 1px solid var(--cb-border-subtle) !important;
        height: 3.5rem !important;
    }
    div[data-testid="stDecoration"] { display: none !important; }
    div[data-testid="stStatusWidget"] { visibility: hidden !important; }

    /* Streamlit Sidebar Canvas */
    [data-testid="stSidebar"] {
        background-color: #0E1424 !important;
        border-right: 1px solid var(--cb-border-subtle) !important;
    }
    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem !important;
        padding-left: 1.25rem !important;
        padding-right: 1.25rem !important;
    }

    /* ------------------------------------------------------------- */
    /* SIDEBAR NAVIGATION BUTTONS (Bulletproof, high contrast)       */
    /* ------------------------------------------------------------- */
    [data-testid="stSidebar"] div.stButton > button {
        display: flex !important;
        align-items: center !important;
        justify-content: flex-start !important;
        text-align: left !important;
        width: 100% !important;
        padding: 11px 16px !important;
        font-family: var(--cb-font-family) !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        margin-bottom: 5px !important;
        transition: all 0.15s ease !important;
    }
    /* Inactive Sidebar Nav Button */
    [data-testid="stSidebar"] div.stButton > button[kind="secondary"] {
        background: #141D2F !important;
        border: 1px solid #253350 !important;
        color: #CBD5E1 !important;
    }
    [data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover {
        background: #1C2740 !important;
        border-color: #3B82F6 !important;
        color: #FFFFFF !important;
        transform: translateX(3px) !important;
    }
    [data-testid="stSidebar"] div.stButton > button[kind="secondary"] p {
        color: #CBD5E1 !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
    }
    [data-testid="stSidebar"] div.stButton > button[kind="secondary"]:hover p {
        color: #FFFFFF !important;
    }
    /* Active (Primary) Sidebar Nav Button */
    [data-testid="stSidebar"] div.stButton > button[kind="primary"] {
        background: #1D2A47 !important;
        border: 1px solid #3B82F6 !important;
        border-left: 5px solid #3B82F6 !important;
        color: #FFFFFF !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.25) !important;
    }
    [data-testid="stSidebar"] div.stButton > button[kind="primary"] p {
        color: #FFFFFF !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
    }

    /* ------------------------------------------------------------- */
    /* CLEAN PAGE HEADER (Readable & Friendly)                       */
    /* ------------------------------------------------------------- */
    .cb-page-header {
        margin-bottom: 2rem;
        padding-bottom: 1.25rem;
        border-bottom: 1px solid var(--cb-border-subtle);
    }
    .cb-page-tag {
        font-size: 0.82rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: var(--cb-accent-gold);
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        margin-bottom: 0.4rem;
    }
    .cb-page-title {
        font-size: 2rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #FFFFFF;
        margin: 0 0 0.5rem 0;
        line-height: 1.25;
    }
    .cb-page-subtitle {
        font-size: 1.05rem;
        color: var(--cb-text-secondary);
        max-width: 850px;
        line-height: 1.6;
    }

    /* ------------------------------------------------------------- */
    /* 3-STEP "HOW IT WORKS" GUIDE BANNER                            */
    /* ------------------------------------------------------------- */
    .cb-guide-container {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 2rem;
    }
    .cb-guide-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 1rem;
    }
    .cb-guide-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #FFFFFF;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .cb-guide-steps {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.25rem;
    }
    @media (max-width: 768px) {
        .cb-guide-steps { grid-template-columns: 1fr; }
    }
    .cb-guide-step-card {
        background: var(--cb-bg-elevated);
        border: 1px solid var(--cb-border-light);
        border-radius: 10px;
        padding: 1.25rem;
        transition: transform 0.15s ease, border-color 0.15s ease;
    }
    .cb-guide-step-card:hover {
        border-color: var(--cb-primary);
        transform: translateY(-2px);
    }
    .cb-step-badge {
        font-size: 0.8rem;
        font-weight: 700;
        color: var(--cb-primary);
        background: rgba(59, 130, 246, 0.15);
        padding: 4px 10px;
        border-radius: 6px;
        display: inline-block;
        margin-bottom: 0.75rem;
    }
    .cb-step-title {
        font-size: 1rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0.4rem;
    }
    .cb-step-desc {
        font-size: 0.9rem;
        color: var(--cb-text-secondary);
        line-height: 1.5;
    }

    /* ------------------------------------------------------------- */
    /* DOCUMENT STATUS BANNER (Clear Starting Point)                 */
    /* ------------------------------------------------------------- */
    .cb-status-banner {
        background: #11223F;
        border: 1px solid #2B487A;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 1.5rem;
    }
    .cb-status-banner-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0.35rem;
    }
    .cb-status-banner-desc {
        font-size: 0.95rem;
        color: #CBD5E1;
        line-height: 1.5;
    }

    /* ------------------------------------------------------------- */
    /* METRICS / STATS CARDS (Comfortable & Clear)                   */
    /* ------------------------------------------------------------- */
    .cb-stat-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.25rem;
        margin-bottom: 2rem;
    }
    @media (max-width: 768px) {
        .cb-stat-grid { grid-template-columns: 1fr; }
    }
    .cb-stat-card {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 10px;
        padding: 1.35rem;
    }
    .cb-stat-header-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.6rem;
    }
    .cb-stat-label {
        font-size: 0.88rem;
        font-weight: 600;
        color: var(--cb-text-muted);
    }
    .cb-stat-value {
        font-size: 2.2rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.1;
        margin-bottom: 0.35rem;
    }
    .cb-stat-subtext {
        font-size: 0.88rem;
        color: var(--cb-text-secondary);
    }

    /* ------------------------------------------------------------- */
    /* CLEAN CARDS & ACTIONS                                         */
    /* ------------------------------------------------------------- */
    .cb-card {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    .cb-card-header {
        font-size: 1.15rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }

    /* Action Cards */
    .cb-action-card {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 10px 10px 0 0;
        padding: 1.25rem;
        min-height: 100px;
        border-bottom: none;
    }
    .cb-action-icon {
        margin-bottom: 0.6rem;
    }
    .cb-action-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0.3rem;
    }
    .cb-action-desc {
        font-size: 0.88rem;
        color: var(--cb-text-secondary);
        line-height: 1.45;
    }

    /* Citation Quotes */
    .cb-citation-item {
        background: var(--cb-bg-elevated);
        border: 1px solid var(--cb-border-subtle);
        border-left: 4px solid var(--cb-primary);
        border-radius: 8px;
        padding: 1.2rem;
        margin-bottom: 1rem;
    }
    .cb-citation-title-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.6rem;
    }
    .cb-citation-badge {
        font-size: 0.82rem;
        font-weight: 700;
        color: #FFFFFF;
        background: var(--cb-primary);
        padding: 3px 9px;
        border-radius: 4px;
    }
    .cb-citation-source {
        font-size: 1rem;
        font-weight: 700;
        color: #FFFFFF;
    }
    .cb-citation-excerpt {
        font-size: 0.95rem;
        color: #E2E8F0;
        line-height: 1.6;
        background: rgba(11, 15, 25, 0.6);
        padding: 0.9rem 1.1rem;
        border-radius: 6px;
        border-left: 2px solid var(--cb-border-light);
        margin-top: 0.5rem;
    }

    /* Timeline Nodes */
    .cb-timeline-node {
        position: relative;
        padding-left: 2.2rem;
        padding-bottom: 1.5rem;
    }
    .cb-timeline-node::before {
        content: "";
        position: absolute;
        left: 8px;
        top: 24px;
        bottom: 0;
        width: 2px;
        background: var(--cb-border-subtle);
    }
    .cb-timeline-node:last-child::before { display: none; }
    .cb-timeline-dot {
        position: absolute;
        left: 0;
        top: 6px;
        width: 18px;
        height: 18px;
        border-radius: 50%;
        background: var(--cb-bg-base);
        border: 2px solid var(--cb-primary);
    }
    .cb-timeline-card {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 8px;
        padding: 1.2rem;
    }
    .cb-timeline-date {
        font-size: 0.9rem;
        font-weight: 700;
        color: var(--cb-primary);
        margin-bottom: 0.3rem;
    }
    .cb-timeline-event {
        font-size: 1rem;
        font-weight: 600;
        color: #FFFFFF;
        line-height: 1.5;
        margin-bottom: 0.4rem;
    }
    .cb-timeline-doc {
        font-size: 0.85rem;
        color: var(--cb-text-muted);
    }

    /* Streamlit Buttons: Big, Clear, Comfortable */
    .stButton > button {
        font-family: var(--cb-font-family) !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        padding: 0.65rem 1.25rem !important;
        border-radius: 8px !important;
        transition: all 0.15s ease !important;
    }
    .stButton > button[kind="primary"] {
        background-color: var(--cb-primary) !important;
        border: 1px solid var(--cb-primary) !important;
        color: #FFFFFF !important;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: var(--cb-primary-hover) !important;
    }
    .stButton > button[kind="secondary"] {
        background-color: var(--cb-bg-elevated) !important;
        border: 1px solid var(--cb-border-light) !important;
        color: #F8FAFC !important;
    }
    .stButton > button[kind="secondary"]:hover {
        background-color: #243350 !important;
        border-color: var(--cb-primary) !important;
    }

    /* Streamlit Input & TextArea */
    .stTextInput input, .stTextArea textarea {
        font-family: var(--cb-font-family) !important;
        font-size: 0.95rem !important;
        background-color: var(--cb-bg-surface) !important;
        border: 1px solid var(--cb-border-subtle) !important;
        border-radius: 8px !important;
        color: #FFFFFF !important;
        padding: 0.75rem 1rem !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: var(--cb-primary) !important;
        box-shadow: 0 0 0 1px var(--cb-primary) !important;
    }

    /* Tabs: Clean and Readable */
    .stTabs [data-baseweb="tab-list"] {
        border-bottom: 1px solid var(--cb-border-subtle) !important;
        gap: 8px !important;
    }
    .stTabs [data-baseweb="tab"] {
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        color: var(--cb-text-muted) !important;
        padding: 0.65rem 1.15rem !important;
        border-radius: 8px 8px 0 0 !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #FFFFFF !important;
        background: rgba(255, 255, 255, 0.04) !important;
    }
    .stTabs [aria-selected="true"] {
        color: var(--cb-primary) !important;
        border-bottom: 2px solid var(--cb-primary) !important;
        font-weight: 700 !important;
    }

    /* ------------------------------------------------------------- */
    /* HIGH-CONTRAST LEGAL TABLES & MARKDOWN TYPOGRAPHY              */
    /* ------------------------------------------------------------- */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: var(--cb-bg-surface) !important;
        border: 1px solid #2A3B5C !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin-top: 1rem !important;
        margin-bottom: 1.5rem !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.45) !important;
    }

    table {
        width: 100% !important;
        border-collapse: separate !important;
        border-spacing: 0 !important;
        margin: 1.5rem 0 !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
        overflow: hidden !important;
        background-color: #0F172A !important;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35) !important;
    }
    thead {
        background-color: #1E293B !important;
    }
    th {
        background-color: #1E293B !important;
        color: #FFFFFF !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
        padding: 1rem 1.25rem !important;
        border-bottom: 2px solid #3B82F6 !important;
        border-right: 1px solid #334155 !important;
        text-align: left !important;
    }
    th:last-child {
        border-right: none !important;
    }
    td {
        padding: 1.1rem 1.25rem !important;
        color: #F8FAFC !important;
        font-size: 0.98rem !important;
        line-height: 1.65 !important;
        border-bottom: 1px solid #1E293B !important;
        border-right: 1px solid #334155 !important;
        background-color: #0B1120 !important;
        vertical-align: top !important;
    }
    td:last-child {
        border-right: none !important;
    }
    tr:nth-child(even) td {
        background-color: #111B2E !important;
    }
    tr:last-child td {
        border-bottom: none !important;
    }
    tr:hover td {
        background-color: #1A263D !important;
    }

    /* High-Contrast Markdown Headers & Paragraphs */
    .stMarkdown h2 {
        color: #FFFFFF !important;
        font-size: 1.4rem !important;
        font-weight: 700 !important;
        margin-top: 1.25rem !important;
        margin-bottom: 0.6rem !important;
        letter-spacing: -0.01em !important;
    }
    .stMarkdown h3 {
        color: #60A5FA !important; /* Sky Blue accent for sections */
        font-size: 1.25rem !important;
        font-weight: 700 !important;
        margin-top: 1.5rem !important;
        margin-bottom: 0.6rem !important;
        border-bottom: 1px solid #1E293B !important;
        padding-bottom: 0.4rem !important;
    }
    .stMarkdown h4 {
        color: #FBBF24 !important; /* Vivid Gold for sub-claims & gap callouts */
        font-size: 1.1rem !important;
        font-weight: 700 !important;
        margin-top: 1.25rem !important;
        margin-bottom: 0.5rem !important;
    }
    .stMarkdown p {
        color: #F1F5F9 !important; /* Crisp, ultra-readable high-contrast text */
        font-size: 1rem !important;
        line-height: 1.7 !important;
    }
    .stMarkdown li {
        color: #F1F5F9 !important;
        font-size: 0.98rem !important;
        line-height: 1.65 !important;
        margin-bottom: 0.35rem !important;
    }
    .stMarkdown strong, .stMarkdown b {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    .stMarkdown em, .stMarkdown i {
        color: #93C5FD !important; /* Light sapphire emphasis */
        font-style: italic !important;
        font-weight: 600 !important;
    }
    .stMarkdown blockquote {
        background: #111A2C !important;
        border-left: 4px solid #3B82F6 !important;
        border-radius: 0 8px 8px 0 !important;
        padding: 0.75rem 1.25rem !important;
        margin: 1rem 0 !important;
        color: #E2E8F0 !important;
    }

    /* Compliance Notice */
    .cb-legal-notice {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-left: 4px solid var(--cb-accent-gold);
        border-radius: 8px;
        padding: 1rem 1.25rem;
        margin-top: 2.5rem;
        font-size: 0.88rem;
        color: var(--cb-text-secondary);
        line-height: 1.55;
        display: flex;
        gap: 0.75rem;
        align-items: flex-start;
    }

    /* ------------------------------------------------------------- */
    /* UPLOAD DROPZONE & INGESTION HUB STYLES                        */
    /* ------------------------------------------------------------- */
    [data-testid="stFileUploader"] section {
        background-color: var(--cb-bg-surface) !important;
        border: 2px dashed var(--cb-border-light) !important;
        border-radius: 12px !important;
        padding: 2rem 1.5rem !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stFileUploader"] section:hover {
        border-color: var(--cb-primary) !important;
        background-color: var(--cb-bg-elevated) !important;
    }
    [data-testid="stFileUploader"] section button {
        background-color: var(--cb-bg-elevated) !important;
        border: 1px solid var(--cb-border-light) !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }

    /* Guidelines Banner */
    .cb-upload-guidelines {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 10px;
        padding: 1rem 1.25rem;
        margin-bottom: 1.5rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
    }
    .cb-upload-guidelines-text {
        font-size: 0.92rem;
        color: var(--cb-text-secondary);
        line-height: 1.5;
    }

    /* Ingestion Mode Segmented Cards */
    .cb-mode-badge {
        display: inline-block;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    /* File Preview Card */
    .cb-file-preview-card {
        background: var(--cb-bg-elevated);
        border: 1px solid var(--cb-primary);
        border-radius: 10px;
        padding: 1.25rem;
        margin: 1.25rem 0;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
    }
    .cb-file-preview-meta {
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    /* Format Badges */
    .cb-badge-pdf {
        background: rgba(239, 68, 68, 0.15);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.35);
        padding: 3px 8px;
        border-radius: 5px;
        font-size: 0.78rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }
    .cb-badge-docx {
        background: rgba(59, 130, 246, 0.15);
        color: #60A5FA;
        border: 1px solid rgba(59, 130, 246, 0.35);
        padding: 3px 8px;
        border-radius: 5px;
        font-size: 0.78rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }
    .cb-badge-txt {
        background: rgba(16, 185, 129, 0.15);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.35);
        padding: 3px 8px;
        border-radius: 5px;
        font-size: 0.78rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }
    .cb-badge-url {
        background: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        border: 1px solid rgba(245, 158, 11, 0.35);
        padding: 3px 8px;
        border-radius: 5px;
        font-size: 0.78rem;
        font-weight: 700;
        font-family: 'JetBrains Mono', monospace;
    }

    /* Post-Ingest Success Gateway */
    .cb-success-gateway {
        background: rgba(16, 185, 129, 0.08);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1.5rem 0;
    }
    .cb-success-gateway-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #34D399;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .cb-success-gateway-desc {
        font-size: 0.95rem;
        color: #E2E8F0;
        margin-bottom: 1.25rem;
        line-height: 1.5;
    }

    /* Document Library Cards */
    .cb-library-card {
        background: var(--cb-bg-surface);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 10px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        transition: all 0.15s ease;
    }
    .cb-library-card:hover {
        border-color: var(--cb-border-light);
        background: var(--cb-bg-elevated);
    }
    .cb-library-card-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 0.6rem;
    }
    .cb-library-card-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #FFFFFF;
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .cb-library-card-meta {
        font-size: 0.88rem;
        color: var(--cb-text-muted);
        display: flex;
        align-items: center;
        gap: 1.25rem;
        margin-bottom: 0.8rem;
    }
    .cb-telemetry-badge {
        background: var(--cb-bg-canvas);
        border: 1px solid var(--cb-border-subtle);
        border-radius: 6px;
        padding: 3px 8px;
        font-size: 0.82rem;
        color: var(--cb-text-secondary);
        font-family: 'JetBrains Mono', monospace;
    }

    /* Pulse Dot */
    .cb-pulse-dot {
        width: 9px;
        height: 9px;
        border-radius: 50%;
        background-color: #10B981;
        box-shadow: 0 0 8px #10B981;
        display: inline-block;
    }
    </style>
    """, unsafe_allow_html=True)


# ==============================================================================
# UI RENDER HELPERS (No Emojis — Pure SVG Icons)
# ==============================================================================

def render_page_header(title: str, subtitle: str, tag: str = "Legal Intelligence", badge_text: str = "Ready"):
    """Renders a clean, friendly, readable page header."""
    pulse = '<span class="cb-pulse-dot" style="margin-right: 5px;"></span>'

    st.markdown(f"""
    <div class="cb-page-header">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
            <div class="cb-page-tag">
                {get_svg_icon("scale", size=15, color="#F59E0B")} {tag}
            </div>
            <div style="background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.3); color: #10B981; font-size: 0.82rem; font-weight: 600; padding: 4px 10px; border-radius: 6px; display: inline-flex; align-items: center;">
                {pulse} {badge_text}
            </div>
        </div>
        <h1 class="cb-page-title">{title}</h1>
        <div class="cb-page-subtitle">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


def render_quick_guide():
    """Renders an intuitive 3-step 'How It Works' guide banner."""
    st.markdown(f"""
    <div class="cb-guide-container">
        <div class="cb-guide-header">
            <div class="cb-guide-title">
                {get_svg_icon("info", size=20, color="#3B82F6")} How to Use CaseBrief AI (3 Simple Steps)
            </div>
        </div>
        <div class="cb-guide-steps">
            <div class="cb-guide-step-card">
                <span class="cb-step-badge">STEP 1</span>
                <div class="cb-step-title">{get_svg_icon("upload", size=16, color="#3B82F6")} Upload Your Case Files</div>
                <div class="cb-step-desc">Add a legal PDF, Word document, contract, or paste text in the <strong>Upload Documents</strong> section.</div>
            </div>
            <div class="cb-guide-step-card">
                <span class="cb-step-badge">STEP 2</span>
                <div class="cb-step-title">{get_svg_icon("search", size=16, color="#3B82F6")} Ask Any Question</div>
                <div class="cb-step-desc">In <strong>Ask & Research</strong>, inquire about claims, breach allegations, or damages. Get answers with exact page citations.</div>
            </div>
            <div class="cb-guide-step-card">
                <span class="cb-step-badge">STEP 3</span>
                <div class="cb-step-title">{get_svg_icon("file-text", size=16, color="#3B82F6")} Review Summary & Dates</div>
                <div class="cb-step-desc">Check <strong>Case Summary</strong> for key parties and damages, and <strong>Case Timeline</strong> for chronological event tracking.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_disclaimer():
    """Renders a clear, readable legal compliance notice."""
    shield_icon = get_svg_icon("shield", size=18, color="#F59E0B")
    st.markdown(f"""
    <div class="cb-legal-notice">
        <div style="flex-shrink: 0; margin-top: 2px;">{shield_icon}</div>
        <div>
            <strong style="color: #FFFFFF;">Legal Notice:</strong>
            CaseBrief AI is an intelligent research assistant designed to aid case review. It does not provide binding legal advice. Always verify extracted citations and dates against the original case records before filing.
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_empty_state(title: str, description: str, action_label: str = None, action_key: str = None) -> bool:
    """Renders a clean, friendly empty state card."""
    book_icon = get_svg_icon("book-open", size=36, color="#94A3B8")
    st.markdown(f"""
    <div class="cb-card" style="text-align: center; padding: 3rem 1.5rem; border: 1px dashed var(--cb-border-light);">
        <div style="display: flex; justify-content: center; margin-bottom: 1rem;">
            <div style="width: 60px; height: 60px; border-radius: 12px; background: rgba(59, 130, 246, 0.1); display: flex; align-items: center; justify-content: center;">
                {book_icon}
            </div>
        </div>
        <div style="font-size: 1.25rem; font-weight: 700; color: #FFFFFF; margin-bottom: 0.5rem;">
            {title}
        </div>
        <div style="font-size: 0.95rem; color: #CBD5E1; max-width: 500px; margin: 0 auto 1.5rem auto; line-height: 1.6;">
            {description}
        </div>
    </div>
    """, unsafe_allow_html=True)

    if action_label and action_key:
        _, col_btn, _ = st.columns([1, 1, 1])
        with col_btn:
            return st.button(action_label, key=action_key, type="primary", use_container_width=True)
    return False


def sanitize_source_display(source_path: str, source_type: str = "") -> str:
    """Sanitizes filepaths into clean, readable document names."""
    if not source_path:
        return "Untitled Document"
    if source_type == "url" or source_path.startswith(("http://", "https://")):
        return source_path
    if source_type == "raw_text":
        clean = " ".join(source_path.split())
        return f'Pasted Text: "{clean[:40]}..."' if len(clean) > 40 else f'Pasted Text: "{clean}"'
    return os.path.basename(source_path)


def mask_api_key(api_key: str) -> str:
    """Safely masks API key strings."""
    if not api_key:
        return "Not Configured"
    if len(api_key) <= 8:
        return "••••••••"
    return f"{api_key[:4]}••••••••{api_key[-4:]}"


def get_format_badge_html(source_type: str) -> str:
    """Returns a high-contrast styled HTML badge for document source types."""
    stype = str(source_type).lower().strip()
    if "pdf" in stype:
        return '<span class="cb-badge-pdf">PDF</span>'
    elif "docx" in stype or "doc" in stype or "word" in stype:
        return '<span class="cb-badge-docx">DOCX</span>'
    elif "txt" in stype or "text" in stype or "raw_text" in stype:
        return '<span class="cb-badge-txt">TXT</span>'
    elif "url" in stype or "web" in stype or "http" in stype:
        return '<span class="cb-badge-url">URL</span>'
    return f'<span class="cb-telemetry-badge">{stype.upper() or "DOC"}</span>'

