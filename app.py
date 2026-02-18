import streamlit as st
from styles import STYLES
from renderer import Renderer
from data import DataManager, CaseManager


# ============================================================================
# PAGE CONFIG & STYLING
# ============================================================================

st.set_page_config(
    page_title="AI Case Analyzer",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown(STYLES, unsafe_allow_html=True)


# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

if "cases" not in st.session_state:
    st.session_state.cases = DataManager.get_sample_data()

if "current_index" not in st.session_state:
    st.session_state.current_index = 0

if "selected_metric" not in st.session_state:
    st.session_state.selected_metric = "All Metrics"

if "selected_status" not in st.session_state:
    st.session_state.selected_status = "All"

if "ai_commentary" not in st.session_state:
    st.session_state.ai_commentary = DataManager.get_ai_commentary()


# ============================================================================
# HEADER
# ============================================================================

Renderer.header(
    "AI Case Analyzer",
    "Real-time evaluation and monitoring dashboard"
)


# ============================================================================
# AI COMMENTARY SECTION
# ============================================================================

Renderer.commentary_section(st.session_state.ai_commentary)


# ============================================================================
# CONTROL SECTION
# ============================================================================

Renderer.divider()

col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    Renderer.dropdown_label("Metric")
    st.selectbox(
        "",
        ["All Metrics", "Score", "Version", "Status"],
        key="metric_select",
        label_visibility="collapsed"
    )

with col2:
    Renderer.dropdown_label("Status")
    st.selectbox(
        "",
        ["All", "Pass", "Fail"],
        key="status_select",
        label_visibility="collapsed"
    )

with col3:
    Renderer.dropdown_label("&nbsp;")
    if st.button("Load Data", use_container_width=True):
        st.session_state.cases = DataManager.get_sample_data()
        st.rerun()


# ============================================================================
# FILTER & VALIDATE
# ============================================================================

filtered_cases = CaseManager.filter_cases(
    st.session_state.cases,
    st.session_state.status_select
)

if not filtered_cases:
    st.warning("No cases match the selected filters.")
    st.stop()

st.session_state.current_index = CaseManager.validate_index(
    st.session_state.current_index,
    len(filtered_cases)
)

# Double-check before accessing
if st.session_state.current_index >= len(filtered_cases):
    st.session_state.current_index = 0

current_case = filtered_cases[st.session_state.current_index]

# Validate case object exists
if not current_case:
    st.error("Error: Current case is None")
    st.stop()


# ============================================================================
# NAVIGATION
# ============================================================================

Renderer.divider()

nav_col1, nav_col2, nav_col3 = st.columns([1, 3, 1])

with nav_col1:
    if st.button(
        "← Previous",
        use_container_width=True,
        disabled=st.session_state.current_index == 0
    ):
        st.session_state.current_index -= 1
        st.rerun()

with nav_col2:
    Renderer.nav_info(st.session_state.current_index, len(filtered_cases))

with nav_col3:
    if st.button(
        "Next →",
        use_container_width=True,
        disabled=st.session_state.current_index >= len(filtered_cases) - 1
    ):
        st.session_state.current_index += 1
        st.rerun()


# ============================================================================
# CASE DETAILS
# ============================================================================

Renderer.divider()

Renderer.case_metadata(current_case)


# ============================================================================
# TWO-COLUMN LAYOUT: LLM RESPONSE & REASON
# ============================================================================

Renderer.two_column_layout(
    "LLM Response",
    current_case.llm_response,
    "LLM Reason",
    current_case.llm_reason
)


# ============================================================================
# FULL-WIDTH: LLM PROMPT
# ============================================================================

Renderer.full_width_section(
    "LLM Prompt",
    current_case.llm_prompt
)