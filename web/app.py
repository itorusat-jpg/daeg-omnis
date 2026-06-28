"""
web/app.py — DAEG OMNIS Observatory
Main entry point. Streamlit multi-page app with sidebar navigation.

Run:
    streamlit run web/app.py
"""

import streamlit as st

st.set_page_config(
    page_title="DAEG OMNIS Observatory",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Sidebar nav links */
[data-testid="stSidebarNav"] a {
    font-size: 0.95rem;
    padding: 0.4rem 0.8rem;
}
/* Metric cards */
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 8px;
    padding: 0.8rem 1rem;
}
/* Golden accent */
.phi-accent { color: #C9A84C; font-weight: 600; }
.state-badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 600;
    letter-spacing: 0.05em;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar brand ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧠 DAEG OMNIS")
    st.markdown(
        "<span class='phi-accent'>φ = 1.618…</span> &nbsp;·&nbsp; "
        "Bio-mimetic Optimizer",
        unsafe_allow_html=True,
    )
    st.divider()
    st.caption("Navigate using the pages above")
    st.divider()
    st.caption("v1.0.0 · Symmetry & Stability Edition")

# ── Landing ───────────────────────────────────────────────────────────────────
st.markdown(
    "<h1 style='text-align:center; margin-top: 2rem;'>🧠 DAEG OMNIS Observatory</h1>",
    unsafe_allow_html=True,
)
st.markdown(
    "<p style='text-align:center; font-size:1.2rem; color: #888;'>"
    "Bio-mimetic gradient modulation · Production Release 1.0"
    "</p>",
    unsafe_allow_html=True,
)

st.divider()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.page_link("pages/01_philosophy.py", label="🌿 Philosophy", use_container_width=True)
    st.caption("The bio-mimetic framework")
with col2:
    st.page_link("pages/02_benchmarks.py", label="📊 Benchmarks", use_container_width=True)
    st.caption("Stage 1–5 validated results")
with col3:
    st.page_link("pages/03_telemetry.py", label="📡 Live Telemetry", use_container_width=True)
    st.caption("Real-time cognitive metrics")
with col4:
    st.page_link("pages/04_portal.py", label="🔑 User Portal", use_container_width=True)
    st.caption("API keys & usage stats")

st.divider()
st.markdown(
    "<p style='text-align:center; color:#555; font-size:0.9rem;'>"
    "Select a page from the sidebar or click a card above"
    "</p>",
    unsafe_allow_html=True,
)
