"""
Research Stats Toolkit — Hub
A single mobile-friendly landing page that links to each statistics app.

HOW TO UPDATE THE LINKS:
  1. Deploy each of the 6 apps on https://share.streamlit.io
  2. Copy each app's URL (looks like https://something.streamlit.app)
  3. Paste it into the matching "url" field in the TOOLS list below.
  4. Commit/push this file — the hub updates automatically.
"""

import streamlit as st

# ---------------------------------------------------------------------------
# EDIT ONLY THIS LIST. Paste each deployed app URL into its "url" field.
# Leave as "#" until you have deployed that app.
# ---------------------------------------------------------------------------
TOOLS = [
    {
        "emoji": "🗺️",
        "title": "Survey Map Maker",
        "desc": "Publication-ready district & taluka survey maps for Gujarat.",
        "url": "https://yptjwrigweafypvktq89ag.streamlit.app/",
    },
    {
        "emoji": "🧪",
        "title": "Factorial CRD",
        "desc": "Factorial ANOVA (Completely Randomized Design) + Duncan's test + PDF report.",
        "url": "https://mqrxtxszyznteelwrqurgu.streamlit.app/",
    },
    {
        "emoji": "🌿",
        "title": "Factorial RBD",
        "desc": "Factorial ANOVA (Randomized Block Design) + Duncan's test + PDF report.",
        "url": "https://dqmptqp7jpl5ssbyakuxki.streamlit.app/",
    },
    {
        "emoji": "📈",
        "title": "Correlation & Regression",
        "desc": "Correlation, heatmaps and regression of pest counts vs weather.",
        "url": "https://3roj9ucpphs8byqz3wifx3.streamlit.app/",
    },
    {
        "emoji": "💊",
        "title": "Probit Analysis",
        "desc": "Dose–response probit analysis for LC50 / LD50 estimation.",
        "url": "https://probit2-rjpteblgrhgcymhfnhg6bw.streamlit.app/",
    },
    {
        "emoji": "🦠",
        "title": "Paired t-test · AUDPC / AUPPC",
        "desc": "Paired t-test and Area Under Disease/Pest Progress Curve calculator.",
        "url": "https://paired-t-test-auppc-and-audpc-ytn28djqgdexaus5gshtkl.streamlit.app/",
    },
]

# ---------------------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Research Stats Toolkit",
    page_icon="🌾",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# A little CSS for bigger, tap-friendly buttons and tidy spacing on phones.
st.markdown(
    """
    <style>
      .block-container {padding-top: 2rem; padding-bottom: 3rem; max-width: 720px;}
      /* Make every button tall and full width — easy to tap on mobile */
      div.stLinkButton > a, div.stButton > button {
          min-height: 3rem;
          font-size: 1.05rem !important;
          font-weight: 600;
          border-radius: 12px;
      }
      .tool-desc {color: #5a6b52; font-size: 0.9rem; margin: 0.1rem 0 0.2rem 0;}
      .hub-header {text-align: center;}
      .hub-footer {text-align: center; color: #8a978a; font-size: 0.8rem; margin-top: 2rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown(
    "<div class='hub-header'>"
    "<h1>🌾 Research Stats Toolkit</h1>"
    "<p style='color:#5a6b52;font-size:1.05rem;'>"
    "A collection of statistics tools for agricultural & PhD research.<br>"
    "Tap any tool to open it. Works on desktop and mobile."
    "</p></div>",
    unsafe_allow_html=True,
)
st.divider()

# ---------------------------------------------------------------------------
# One card per tool — a single vertical column stacks perfectly on phones.
# ---------------------------------------------------------------------------
missing = 0
for tool in TOOLS:
    with st.container(border=True):
        label = f"{tool['emoji']}  {tool['title']}"
        ready = tool["url"] and tool["url"] != "#"
        if ready:
            st.link_button(label, tool["url"], use_container_width=True)
        else:
            missing += 1
            st.button(label, use_container_width=True, disabled=True,
                      help="Not deployed yet — paste this tool's URL into app.py")
        st.markdown(f"<p class='tool-desc'>{tool['desc']}</p>", unsafe_allow_html=True)

# Gentle reminder shown only while some links are still placeholders.
if missing:
    st.info(
        f"{missing} tool link(s) not set yet. After you deploy each app on "
        "share.streamlit.io, paste its URL into the TOOLS list in app.py.",
        icon="ℹ️",
    )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    "<div class='hub-footer'>Built with Streamlit · "
    "Add to your phone's home screen for quick access.</div>",
    unsafe_allow_html=True,
)
