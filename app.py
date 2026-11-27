import streamlit as st
from mock_data import init_session_state
from styles import ECOLAB_LOGO_SVG, inject_global_css
from pages_source import render_source_page
from pages_ado import render_ado_page
from pages_snow import render_servicenow_page
from pages_data import render_data_availability_page

PAGE_TO_NAV_KEY = {
    "Add New Source": "add",
    "ADO Features": "ado",
    "ServiceNow Tickets": "snow",
    "Data Availability": "data",
}

PAGE_TITLES = {
    "Add New Source": "Add New Source System",
    "ADO Features": "Add ADO Feature",
    "ServiceNow Tickets": "Create / Link ServiceNow Ticket",
    "Data Availability": "Snowflake Data Availability",
}

init_session_state()
active_page = st.session_state["active_page"]
active_nav_key = PAGE_TO_NAV_KEY.get(active_page, "add")

st.set_page_config(
    page_title=f"Tier 3 Source System Tracker - {PAGE_TITLES.get(active_page, active_page)}",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_global_css(active_nav_key)


@st.dialog("User Guide - Tier 3 Source System Tracker")
def show_user_guide():
    if active_page == "Add New Source":
        st.markdown(
            """
            **How to onboard a Tier 3 Source System:**
            1. **Source System Information:** Enter the official system name, abbreviation, purpose description, type, and criticality.
            2. **Business & Ownership Details:** Select the internal Ecolab department and provide Business Owner & SME contact details.
            3. **Vendor Information:** Specify the vendor organization and primary point of contact.
            4. **Source Database Details:** Provide database engine type, database name, and host/port connection details.
            5. **Additional Information & Attachments:** Select planned ingestion cadence, expected go-live date, and attach supporting architecture/schema files.

            All saved entries are stored in **Snowflake** and immediately available across ADO Features, ServiceNow Tickets, and Data Availability.
            """
        )
    elif active_page == "ADO Features":
        st.markdown(
            """
            **How to create & link an Azure DevOps Feature:**
            1. **Feature Information:** Enter the ADO Feature ID (`FEATURE-XXXX`), title, description, type, priority, and current state.
            2. **Link to Source System:** Choose the Tier 3 source system this feature supports along with the business justification and target dates.
            3. **Ownership & Assignment:** Assign the responsible engineer/team and optionally specify Area Path and Tags.
            4. **Additional Links & Details:** Attach the direct Azure DevOps URL, related Epics/Stories/Tasks, dependencies, and supporting files.
            """
        )
    elif active_page == "ServiceNow Tickets":
        st.markdown(
            """
            **How to create or link a ServiceNow Ticket:**
            1. **Ticket Information:** Specify ticket type (Request, Demand, Incident, Change) and either enter an existing ticket number or create a new one.
            2. **Link to Source System:** Connect the ticket to a Tier 3 Source System and optional ADO Feature, plus request purpose and requestor info.
            3. **Assignment & Ownership:** Assign group/assignee and configure priority, impact, and urgency.
            4. **Approval & Security Details:** Indicate whether security review is required and choose the relevant security domain and risk classification.
            """
        )
    else:
        st.markdown(
            """
            **How to inspect Snowflake Data Availability:**
            1. **Select Source System:** Pick the Tier 3 source system to inspect its underlying database engine and summary.
            2. **Snowflake Connection Details:** Switch between **DEV**, **TEST**, and **PRD** tabs to review or update target Snowflake database, warehouse, and role settings.
            3. **Test Connection & Fetch:** Test new connection credentials and click **Fetch Schemas & Tables** to pull the latest Snowflake metadata.
            4. **Browse Schemas & Preview Rows:** Filter schemas on the left, search tables on the right, and click **Preview** on any row to inspect sample data.
            """
        )


# ---------------------------------------------------------------------------
# Sidebar Navigation
# ---------------------------------------------------------------------------
NAV_ITEMS = [
    ("home", "Home", None),
    ("add", "Add New Source", "Add New Source"),
    ("sources", "Source Systems", None),
    ("ado", "ADO Features", "ADO Features"),
    ("snow", "ServiceNow Tickets", "ServiceNow Tickets"),
    ("data", "Data Availability", "Data Availability"),
    ("reports", "Reports", None),
]

with st.sidebar:
    st.markdown(
        f'<div class="sidebar-logo-box">{ECOLAB_LOGO_SVG}</div>',
        unsafe_allow_html=True,
    )
    for nav_key, label, target_page in NAV_ITEMS:
        with st.container(key=f"nav_{nav_key}"):
            if st.button(label, key=f"sidebar_btn_{nav_key}", use_container_width=True):
                if target_page:
                    st.session_state["active_page"] = target_page
                    st.rerun()
                else:
                    st.toast(f"'{label}' view is available in the full enterprise release.", icon="ℹ️")

# ---------------------------------------------------------------------------
# Persistent Top Header Bar
# ---------------------------------------------------------------------------
search_placeholder = (
    "Search source systems..."
    if active_page == "Add New Source"
    else "Search source systems, features, tickets..."
)

st.markdown(
    f"""
    <div class="top-header-bar">
        <div class="top-header-left">
            <div class="top-header-title">Tier 3 Source System Tracker</div>
            <div class="top-header-subtitle">Capture &bull; Track &bull; Approve &bull; Monitor</div>
        </div>
        <div class="top-header-right">
            <div class="header-search-box">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="11" cy="11" r="8"></circle>
                    <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
                </svg>
                <input type="text" placeholder="{search_placeholder}" aria-label="Search tracker" />
            </div>
            <div class="header-help-btn" title="Help">?</div>
            <div class="header-user-chip">
                <div class="header-avatar">VB</div>
                <div class="header-user-info">
                    <div class="header-user-name">Vijayan, Baskar</div>
                    <div class="header-user-role">Architect</div>
                </div>
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#64748b" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="6 9 12 15 18 9"></polyline>
                </svg>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Active Page Dispatch
# ---------------------------------------------------------------------------
if active_page == "Add New Source":
    render_source_page(show_user_guide)
elif active_page == "ADO Features":
    render_ado_page(show_user_guide)
elif active_page == "ServiceNow Tickets":
    render_servicenow_page(show_user_guide)
elif active_page == "Data Availability":
    render_data_availability_page(show_user_guide)
