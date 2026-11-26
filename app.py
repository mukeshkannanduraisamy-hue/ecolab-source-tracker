import streamlit as st

st.set_page_config(
    page_title="Tier 3 Source System Tracker - Add New Source System",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Official Ecolab Vector Logo SVG
# ---------------------------------------------------------------------------
ECOLAB_LOGO_SVG = """
<svg viewBox="0 0 334 64" width="128" height="25" xmlns="http://www.w3.org/2000/svg">
  <g transform="matrix(1.25,0,0,-1.25,-347.82319,413.70518)" id="g10">
    <path d="m 378.78122,311.50764 c -1.01079,0.0991 -1.65333,-0.16762 -2.38984,-0.34032 -5.10984,3.02222 -10.7581,6.42032 -15.87048,8.87365 4.50794,-3.57079 9.34603,-6.80889 13.48064,-10.75301 -0.4927,-0.0762 -0.40127,-0.73397 -0.85334,-0.85334 -5.00825,2.61588 -10.19936,5.9581 -15.01714,8.19302 4.8,-3.67746 9.68889,-7.26349 14.33651,-11.09333 -0.11429,-0.96762 0.15492,-1.55175 0.34032,-2.21969 -2.80889,-5.32571 -6.35937,-10.82158 -8.7035,-16.04317 3.47937,4.54349 6.68699,9.35619 10.58032,13.48317 0.0762,-0.49269 0.73397,-0.40127 0.85334,-0.85333 -2.41778,-5.14794 -5.96064,-10.08254 -8.02032,-15.01714 3.5073,4.91174 7.26095,9.57714 10.92317,14.33651 1.01334,-0.10413 1.70159,0.11682 2.3873,0.34031 5.10985,-2.96889 10.74286,-6.32381 15.87302,-8.70349 -4.58667,3.37778 -9.13016,6.79619 -13.48317,10.41016 0.45206,0.1727 0.46222,0.78984 0.85333,1.02349 5.05905,-2.5092 10.16381,-5.87936 15.01968,-8.02032 -4.80254,3.56064 -9.52889,7.19747 -14.16635,10.92318 -0.0736,0.83302 -0.35047,1.46794 -0.34032,2.3873 2.85715,5.22159 6.2908,10.77587 8.7035,15.87302 -3.49969,-4.52064 -6.84191,-9.20127 -10.58032,-13.48318 -0.30222,0.32508 -0.72381,0.5308 -1.02603,0.85334 2.6692,4.95492 5.90984,10.24761 8.19301,15.01968 -3.68762,-4.78984 -7.26349,-9.68889 -11.09333,-14.33651 m -1.70667,19.45651 3.07302,0 c 9.21651,-0.88127 15.65714,-5.1708 19.79682,-11.60635 4.21588,-6.56 5.75492,-16.42413 1.87683,-24.74667 -3.83492,-8.23111 -10.64635,-13.56444 -21.67365,-14.84698 l -3.07302,0 c -7.34476,0.51301 -12.81777,3.86032 -16.8965,8.02032 -4.10413,4.18793 -7.16699,10.23746 -7.16699,17.57968 0,14.79619 10.65651,23.98222 24.06349,25.6" style="fill:#0072ce;fill-opacity:1;fill-rule:evenodd;stroke:none" />
    <path d="m 460.01852,299.56072 9.04635,0 c -1.59746,5.45778 -2.7327,11.37524 -4.60952,16.55365 -1.55429,-5.44254 -2.92826,-11.06286 -4.43683,-16.55365 m -6.99683,30.03682 23.38032,0 c 4.94222,-16.33269 10.14603,-32.40634 15.18984,-48.63999 l -17.74984,0 c -0.40635,2.32381 -1.07682,4.38603 -1.70666,6.48634 l -15.18985,0 c -0.68825,-2.0419 -1.28508,-4.17523 -1.70666,-6.48634 l -17.7473,0 c 5.23682,16.15492 10.03936,32.74158 15.53015,48.63999" style="fill:#0072ce;fill-opacity:1;fill-rule:evenodd;stroke:none" />
    <path d="m 278.25855,329.42764 c 12.17524,-0.11429 24.80254,0.22857 36.69333,-0.17016 -0.11428,-4.49524 0.22857,-9.44254 -0.17016,-13.65333 l -20.30984,0 0,-4.09651 17.74984,0 c -0.11428,-4.15238 0.22604,-8.75936 -0.17015,-12.62984 l -17.57969,0 0,-3.92381 c 6.7708,-0.11429 13.99365,0.22603 20.48,-0.1727 -0.11428,-4.55111 0.22857,-9.55682 -0.17016,-13.82349 l -36.52317,0 0,48.46984 z" style="fill:#0072ce;fill-opacity:1;fill-rule:evenodd;stroke:none" />
    <path d="m 352.32786,329.42764 0,-13.82349 c -8.58667,0.48 -15.73333,-0.22603 -18.26032,-5.80318 -2.36952,-5.22666 -0.0432,-11.02222 4.09397,-13.31301 3.3473,-1.85143 8.57397,-1.62032 14.16635,-1.53397 l 0,-13.99619 c -15.78921,-0.93968 -26.77079,1.21397 -32.42667,10.06984 -4.54349,7.11619 -4.87365,17.95302 -1.36635,25.6 4.97016,10.83175 16.53842,14.21968 33.79302,12.8" style="fill:#0072ce;fill-opacity:1;fill-rule:evenodd;stroke:none" />
    <path d="m 406.42919,329.42764 16.04317,0 0,-34.30349 c 5.51873,-0.39873 11.77651,-0.0584 17.57715,-0.17016 -1.54667,-4.65524 -3.00953,-9.39429 -4.60699,-13.99619 l -29.18349,0 0,47.95682 c -0.0152,0.24381 -0.0279,0.48508 0.17016,0.51302" style="fill:#0072ce;fill-opacity:1;fill-rule:evenodd;stroke:none" />
    <path d="m 517.87455,293.07539 c 1.50349,1.50349 1.4019,4.61968 0.17016,6.14349 -1.67873,2.08 -5.87429,1.13524 -9.21651,1.36635 -0.39619,-2.56 -0.0508,-8.58667 -0.17016,-8.70349 3.60127,0.20825 7.45397,-0.56889 9.21651,1.19365 m -1.02349,19.11619 c 1.84381,1.61524 1.35619,5.10984 -0.51302,6.14349 -1.92508,1.06413 -6.42285,0.51048 -7.68,0.51048 l 0,-7.50984 c 2.91556,0 6.54476,-0.58921 8.19302,0.85587 m -23.89334,17.23683 c 1.93778,-0.033 26.70731,2.61841 34.81651,-2.04953 4.81016,-2.76825 8.28191,-10.52698 4.43683,-17.06666 -1.16064,-1.96826 -2.93334,-3.18223 -5.46286,-4.09397 4.32508,-1.88191 8.20318,-4.72889 8.53333,-10.58286 1.11492,-19.72571 -24.71365,-13.75492 -42.49396,-14.67683 l 0,47.95683 c -0.0152,0.24127 -0.0279,0.48254 0.17015,0.51302" style="fill:#0072ce;fill-opacity:1;fill-rule:evenodd;stroke:none" />
  </g>
</svg>
"""

NAV_ICONS = {
    "home": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
    "add": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><line x1="12" y1="8" x2="12" y2="16"/><line x1="8" y1="12" x2="16" y2="12"/></svg>',
    "sources": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>',
    "ado": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>',
    "snow": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>',
    "data": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><path d="M9 15l2 2 4-4"/></svg>',
    "reports": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>',
}

CARD_ICONS = {
    "system": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#1d4ed8" xmlns="http://www.w3.org/2000/svg"><rect x="3" y="3" width="18" height="18" rx="3" fill="#1d4ed8"/><path d="M12 8V16M8 12H16" stroke="white" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "business": '<svg width="17" height="17" viewBox="0 0 24 24" fill="#15803d" xmlns="http://www.w3.org/2000/svg"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/></svg>',
    "vendor": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#5b21b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/></svg>',
    "db": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#b45309" xmlns="http://www.w3.org/2000/svg"><ellipse cx="12" cy="5.5" rx="8" ry="3"/><path d="M4 8.5v3.5c0 1.66 3.58 3 8 3s8-1.34 8-3V8.5c-1.72 1.14-4.67 1.8-8 1.8s-6.28-.66-8-1.8z"/><path d="M4 14.5V18c0 1.66 3.58 3 8 3s8-1.34 8-3v-3.5c-1.72 1.14-4.67 1.8-8 1.8s-6.28-.66-8-1.8z"/></svg>',
    "additional": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" fill="#bfdbfe"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><line x1="10" y1="9" x2="8" y2="9"/></svg>',
    "attach": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg>',
    "info": '<svg width="17" height="17" viewBox="0 0 24 24" fill="#1d4ed8" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="10"/><line x1="12" y1="11" x2="12" y2="16" stroke="white" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="7.5" r="1.25" fill="white"/></svg>',
}

# ---------------------------------------------------------------------------
# Global CSS Styling for Exact Alignment, Sizing & Single-Screen Fit
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    /* Hide Streamlit default chrome & sidebar top spacer */
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    [data-testid="stSidebarHeader"],
    [data-testid="stSidebarCollapseButton"],
    [data-testid="collapsedControl"],
    footer {
        display: none !important;
        height: 0 !important;
        min-height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
    }

    html, body, [class*="css"] {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    }

    .stApp {
        background-color: #f3f6fa !important;
    }

    /* Main container flush to top and sides */
    .stMainBlockContainer,
    [data-testid="stMainBlockContainer"] {
        padding-top: 0 !important;
        padding-left: 0 !important;
        padding-right: 0 !important;
        padding-bottom: 0.4rem !important;
        max-width: 100% !important;
    }

    [data-testid="stMainBlockContainer"] > div > div > [data-testid="stVerticalBlock"] {
        gap: 0 !important;
    }

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #eef2f6 !important;
        border-right: 1px solid #dde4ed !important;
        width: 210px !important;
        min-width: 210px !important;
        max-width: 210px !important;
    }

    section[data-testid="stSidebar"] > div:first-child,
    [data-testid="stSidebarContent"],
    [data-testid="stSidebarUserContent"] {
        padding: 0 !important;
        margin: 0 !important;
    }

    [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"] {
        gap: 0 !important;
    }

    .sidebar-logo-box {
        height: 52px;
        background-color: #ffffff;
        border-bottom: 1px solid #dde4ed;
        display: flex;
        align-items: center;
        padding: 0 18px;
    }

    .sidebar-nav {
        padding: 12px 10px;
        display: flex;
        flex-direction: column;
        gap: 3px;
    }

    .sidebar-item {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 11px;
        border-radius: 6px;
        font-size: 13px;
        font-weight: 500;
        color: #334155;
        cursor: pointer;
        text-decoration: none;
        transition: background-color 0.15s ease;
    }

    .sidebar-item:hover {
        background-color: #e2e8f0;
    }

    .sidebar-item.active {
        background-color: #d6e6fb;
        color: #1e40af;
        font-weight: 600;
        border-left: 3px solid #1d4ed8;
        padding-left: 8px;
    }

    .sidebar-item svg {
        flex-shrink: 0;
        color: #475569;
    }

    .sidebar-item.active svg {
        color: #1d4ed8;
    }

    /* Top Header Bar */
    .top-header-bar {
        height: 52px;
        background-color: #ffffff;
        border-bottom: 1px solid #dde4ed;
        padding: 0 24px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 10px;
    }

    .top-header-left {
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    .top-header-title {
        font-size: 15.5px;
        font-weight: 700;
        color: #0f172a;
        line-height: 1.2;
    }

    .top-header-subtitle {
        font-size: 11px;
        color: #64748b;
        margin-top: 2px;
    }

    .top-header-right {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .header-search-box {
        display: flex;
        align-items: center;
        gap: 8px;
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 6px;
        padding: 0 10px;
        height: 30px;
        width: 240px;
    }

    .header-search-box input {
        border: none;
        outline: none;
        background: transparent;
        font-size: 12px;
        color: #1e293b;
        width: 100%;
    }

    .header-search-box input::placeholder {
        color: #94a3b8;
    }

    .header-help-btn {
        width: 22px;
        height: 22px;
        border-radius: 50%;
        border: 1.6px solid #334155;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 12px;
        font-weight: 700;
        color: #334155;
        cursor: pointer;
    }

    .header-user-chip {
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .header-avatar {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        background-color: #0b5ed7;
        color: #ffffff;
        font-size: 11px;
        font-weight: 700;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .header-user-info {
        display: flex;
        flex-direction: column;
        line-height: 1.2;
    }

    .header-user-name {
        font-size: 12px;
        font-weight: 600;
        color: #0f172a;
    }

    .header-user-role {
        font-size: 10.5px;
        color: #64748b;
    }

    /* Inner Page Content Wrapper */
    .st-key-page_body {
        padding: 0 24px !important;
    }

    .st-key-page_body > div {
        gap: 0.45rem !important;
    }

    /* Title Row Wrapper - explicit height & bottom spacing prevents any overlap */
    .st-key-title_row {
        margin-bottom: 4px !important;
        min-height: 44px !important;
    }

    .st-key-title_row [data-testid="stMarkdownContainer"] {
        margin-bottom: 0 !important;
    }

    .page-title-block {
        display: flex;
        flex-direction: column;
        gap: 2px;
        padding-bottom: 2px;
    }

    .page-title-text {
        font-size: 20px;
        font-weight: 700;
        color: #0f172a;
        line-height: 1.2;
        margin: 0;
    }

    .page-subtitle-text {
        font-size: 11.5px;
        color: #64748b;
        line-height: 1.3;
        margin: 0;
    }

    /* View User Guide Button */
    .st-key-btn_user_guide button {
        background-color: #eef5ff !important;
        color: #1d4ed8 !important;
        border: 1px solid #bfdbfe !important;
        border-radius: 6px !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        padding: 0.2rem 0.7rem !important;
        min-height: 31px !important;
        height: 31px !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04) !important;
    }

    .st-key-btn_user_guide button:hover {
        background-color: #dbeafe !important;
        border-color: #93c5fd !important;
    }

    /* Card Containers & Exact Row-Aligned Heights */
    .st-key-card_1,
    .st-key-card_2,
    .st-key-card_3,
    .st-key-card_4,
    .st-key-card_5,
    .st-key-card_6 {
        background-color: #ffffff !important;
        border: 1px solid #dce3ec !important;
        border-radius: 8px !important;
        padding: 0 !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04) !important;
        overflow: hidden !important;
        margin-bottom: 10px !important;
    }

    /* Exact identical Row-1 height (Cards 1 & 2) so Cards 3 & 4 align at exact same Y */
    .st-key-card_1,
    .st-key-card_2 {
        min-height: 480px !important;
        height: 480px !important;
    }

    /* Exact identical Row-2 height (Cards 3 & 4) so bottom edges align cleanly */
    .st-key-card_3,
    .st-key-card_4 {
        min-height: 338px !important;
        height: 338px !important;
    }

    /* Column 3 proportional heights */
    .st-key-card_5 {
        min-height: 338px !important;
        height: 338px !important;
    }

    .st-key-card_6 {
        min-height: 200px !important;
        height: 200px !important;
    }

    .st-key-card_1 [data-testid="stVerticalBlock"],
    .st-key-card_2 [data-testid="stVerticalBlock"],
    .st-key-card_3 [data-testid="stVerticalBlock"],
    .st-key-card_4 [data-testid="stVerticalBlock"],
    .st-key-card_5 [data-testid="stVerticalBlock"],
    .st-key-card_6 [data-testid="stVerticalBlock"] {
        gap: 0 !important;
    }

    /* Card Header Banners */
    .card-header {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 7px 14px;
        font-size: 13px;
        font-weight: 700;
        border-bottom: 1px solid transparent;
    }

    .card-header-blue {
        background-color: #dbeafe;
        color: #1e3a8a;
        border-bottom-color: #bfdbfe;
    }

    .card-header-green {
        background-color: #dcfce7;
        color: #166534;
        border-bottom-color: #bbf7d0;
    }

    .card-header-purple {
        background-color: #ede9fe;
        color: #4c1d95;
        border-bottom-color: #ddd6fe;
    }

    .card-header-amber {
        background-color: #fef3c7;
        color: #92400e;
        border-bottom-color: #fde68a;
    }

    .card-header-attach {
        background-color: #ffffff;
        color: #1d4ed8;
        border-bottom: 1px solid #e2e8f0;
        padding: 7px 14px;
        font-size: 13px;
    }

    /* Generous Card Body Padding */
    .st-key-card_1_body,
    .st-key-card_2_body,
    .st-key-card_3_body,
    .st-key-card_4_body,
    .st-key-card_5_body,
    .st-key-card_6_body {
        padding: 13px 15px 14px 15px !important;
    }

    /* Proper Gap ABOVE each input box / label (10px) and BELOW label (6px) */
    [data-testid="stWidgetLabel"] {
        min-height: unset !important;
        margin-top: 10px !important;
        margin-bottom: 6px !important;
        padding-bottom: 0 !important;
    }

    /* First field in each card body has no redundant top margin */
    .st-key-card_1_body [data-testid="stElementContainer"]:first-child [data-testid="stWidgetLabel"],
    .st-key-card_2_body [data-testid="stElementContainer"]:first-child [data-testid="stWidgetLabel"],
    .st-key-card_3_body [data-testid="stElementContainer"]:first-child [data-testid="stWidgetLabel"],
    .st-key-card_4_body [data-testid="stLayoutWrapper"]:first-child [data-testid="stWidgetLabel"],
    .st-key-card_5_body [data-testid="stElementContainer"]:first-child [data-testid="stWidgetLabel"] {
        margin-top: 1px !important;
    }

    .st-key-card_4_body [data-testid="stHorizontalBlock"] {
        gap: 0.65rem !important;
    }

    [data-testid="stWidgetLabel"] p {
        font-size: 11.5px !important;
        font-weight: 600 !important;
        color: #1e293b !important;
        margin-bottom: 0 !important;
        line-height: 1.25 !important;
    }

    /* Crisp White Inputs, Selectboxes & Date Input (Compact 30px height) */
    [data-testid="stTextInput"] div[data-baseweb="input"],
    [data-testid="stTextInput"] div[data-baseweb="base-input"],
    [data-testid="stTextInput"] div[data-baseweb="input"] > div,
    [data-testid="stTextInput"] input,
    [data-testid="stDateInput"] div[data-baseweb="input"],
    [data-testid="stDateInput"] div[data-baseweb="base-input"],
    [data-testid="stDateInput"] div[data-baseweb="input"] > div,
    [data-testid="stDateInput"] input,
    [data-testid="stTextArea"] div[data-baseweb="textarea"],
    [data-testid="stTextArea"] div[data-baseweb="base-input"],
    [data-testid="stTextArea"] div[data-baseweb="textarea"] > div,
    [data-testid="stTextArea"] textarea,
    [data-testid="stSelectbox"] div[data-baseweb="select"],
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div,
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div > div {
        background-color: #ffffff !important;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"],
    [data-testid="stDateInput"] div[data-baseweb="input"],
    [data-testid="stTextArea"] div[data-baseweb="textarea"],
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        border: 1px solid #cbd5e1 !important;
        border-radius: 5px !important;
    }

    [data-testid="stTextInput"] div[data-baseweb="input"],
    [data-testid="stTextInput"] div[data-baseweb="base-input"],
    [data-testid="stDateInput"] div[data-baseweb="input"],
    [data-testid="stDateInput"] div[data-baseweb="base-input"] {
        height: 30px !important;
        min-height: 30px !important;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stDateInput"] input {
        border: none !important;
        height: 28px !important;
        min-height: 28px !important;
        font-size: 11.5px !important;
        color: #1e293b !important;
        padding: 2px 9px !important;
    }

    [data-testid="stTextArea"] textarea {
        border: none !important;
        font-size: 11.5px !important;
        color: #1e293b !important;
        padding: 5px 9px 18px 9px !important;
        line-height: 1.32 !important;
    }

    [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        min-height: 30px !important;
        height: 30px !important;
        font-size: 11.5px !important;
    }

    /* Placeholder color */
    input::placeholder,
    textarea::placeholder {
        color: #94a3b8 !important;
        opacity: 1 !important;
        font-size: 11.5px !important;
    }

    /* Character counter positioned cleanly INSIDE bottom-right of textarea */
    .char-counter {
        text-align: right;
        font-size: 10px;
        color: #64748b;
        margin-top: -24px;
        margin-right: 12px;
        position: relative;
        z-index: 5;
        pointer-events: none;
        height: 14px;
        line-height: 14px;
        margin-bottom: 4px;
    }

    /* Hide Streamlit's built-in "Press Ctrl+Enter" instruction */
    [data-testid="InputInstructions"] {
        display: none !important;
    }

    /* File Uploader Dropzone Styling */
    [data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
        background-color: #f8fbff !important;
        border: 1.5px dashed #93c5fd !important;
        border-radius: 7px !important;
        padding: 10px 10px !important;
        text-align: center !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        min-height: 138px !important;
        position: relative !important;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='30' height='30' viewBox='0 0 24 24' fill='none' stroke='%231d4ed8' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242'/%3E%3Cpath d='M12 12v9'/%3E%3Cpath d='m16 16-4-4-4 4'/%3E%3C/svg%3E");
        background-repeat: no-repeat !important;
        background-position: center 14px !important;
        background-size: 28px 28px !important;
    }

    /* Keep file uploader dropzone clickable while hiding default Streamlit clutter */
    [data-testid="stFileUploaderDropzone"] > div,
    [data-testid="stFileUploaderDropzone"] button {
        opacity: 0 !important;
        position: relative !important;
        z-index: 2 !important;
    }

    [data-testid="stFileUploaderDropzone"]::before {
        content: "Drag and drop files here";
        position: absolute;
        top: 50px;
        left: 0;
        right: 0;
        text-align: center;
        font-size: 12px;
        font-weight: 700;
        color: #1e293b;
        pointer-events: none;
    }

    [data-testid="stFileUploaderDropzone"]::after {
        content: "or click to browse\\A Supported formats: PDF, Excel, Word, PNG, JPG\\A Max size: 10 MB per file";
        white-space: pre;
        position: absolute;
        top: 68px;
        left: 0;
        right: 0;
        text-align: center;
        font-size: 10.4px;
        color: #64748b;
        line-height: 1.42;
        pointer-events: none;
    }

    /* Note Callout Card */
    .note-card {
        background-color: #eaf2fe;
        border: 1px solid #bfdbfe;
        border-radius: 8px;
        padding: 11px 13px;
        display: flex;
        align-items: flex-start;
        gap: 9px;
        min-height: 94px;
    }

    .note-card-icon {
        flex-shrink: 0;
        margin-top: 1px;
    }

    .note-card-title {
        font-size: 12.5px;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 2px;
    }

    .note-card-text {
        font-size: 11.2px;
        color: #334155;
        line-height: 1.4;
    }

    /* Bottom Action Buttons */
    .st-key-btn_cancel button {
        background-color: #e2e8f0 !important;
        color: #334155 !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 6px !important;
        font-size: 12.5px !important;
        font-weight: 600 !important;
        height: 34px !important;
        min-height: 34px !important;
        width: 100% !important;
    }

    .st-key-btn_cancel button:hover {
        background-color: #cbd5e1 !important;
    }

    .st-key-btn_save button {
        background-color: #0b66e4 !important;
        color: #ffffff !important;
        border: 1px solid #0b66e4 !important;
        border-radius: 6px !important;
        font-size: 12.5px !important;
        font-weight: 600 !important;
        height: 34px !important;
        min-height: 34px !important;
        width: 100% !important;
    }

    .st-key-btn_save button:hover {
        background-color: #0952b8 !important;
        border-color: #0952b8 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar (Exact Static Single-Page Navigation Layout)
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        f'<div class="sidebar-logo-box">{ECOLAB_LOGO_SVG}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="sidebar-nav">
            <div class="sidebar-item">{NAV_ICONS["home"]}<span>Home</span></div>
            <div class="sidebar-item active">{NAV_ICONS["add"]}<span>Add New Source</span></div>
            <div class="sidebar-item">{NAV_ICONS["sources"]}<span>Source Systems</span></div>
            <div class="sidebar-item">{NAV_ICONS["ado"]}<span>ADO Features</span></div>
            <div class="sidebar-item">{NAV_ICONS["snow"]}<span>ServiceNow Tickets</span></div>
            <div class="sidebar-item">{NAV_ICONS["data"]}<span>Data Availability</span></div>
            <div class="sidebar-item">{NAV_ICONS["reports"]}<span>Reports</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# Top Header Bar
# ---------------------------------------------------------------------------
st.markdown(
    """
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
                <input type="text" placeholder="Search source systems..." aria-label="Search source systems" />
            </div>
            <div class="header-help-btn" title="Help">?</div>
            <div class="header-user-chip">
                <div class="header-avatar">VB</div>
                <div class="header-user-info">
                    <div class="header-user-name">Vijayan, Baskar</div>
                    <div class="header-user-role">Architect</div>
                </div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# User Guide Dialog
# ---------------------------------------------------------------------------
@st.dialog("User Guide - Add New Source System")
def show_user_guide():
    st.markdown(
        """
        **How to onboard a Tier 3 Source System:**
        1. **Source System Information:** Enter the official system name, abbreviation, purpose description, type, and criticality.
        2. **Business & Ownership Details:** Select the internal Ecolab department and provide Business Owner & SME contact details.
        3. **Vendor Information:** Specify the vendor organization and primary point of contact.
        4. **Source Database Details:** Provide database engine type, database name, and host/port connection details.
        5. **Additional Information & Attachments:** Select planned ingestion cadence, expected go-live date, and attach supporting architecture/schema files.

        All saved entries are stored in **Snowflake** and trigger downstream **ADO** and **ServiceNow** workflows.
        """
    )


def clear_form():
    keys_to_clear = [
        "sys_name",
        "sys_short",
        "sys_desc",
        "sys_type",
        "sys_crit",
        "dept",
        "biz_owner",
        "biz_email",
        "sme_name",
        "sme_email",
        "other_stakeholders",
        "vendor_name",
        "vendor_poc",
        "vendor_email",
        "vendor_support",
        "db_type",
        "db_name",
        "db_host",
        "db_port",
        "db_conn_details",
        "planned_ingestion",
        "go_live_date",
        "comments",
    ]
    for k in keys_to_clear:
        if k in st.session_state:
            if k in {"sys_type", "sys_crit", "dept", "db_type", "planned_ingestion", "go_live_date"}:
                st.session_state[k] = None
            else:
                st.session_state[k] = ""


# ---------------------------------------------------------------------------
# Main Page Body
# ---------------------------------------------------------------------------
with st.container(key="page_body"):
    # Page Title & View User Guide Button Row
    with st.container(key="title_row"):
        title_col, guide_col = st.columns([6.5, 1.1], vertical_alignment="center")
        with title_col:
            st.markdown(
                '<div class="page-title-block">'
                '<div class="page-title-text">Add New Source System</div>'
                '<div class="page-subtitle-text">Provide details about the Tier 3 source system. This information will be stored in Snowflake and used to track ADO features, ServiceNow approvals and data availability.</div>'
                '</div>',
                unsafe_allow_html=True,
            )
        with guide_col:
            with st.container(key="btn_user_guide"):
                if st.button("📖  View User Guide", use_container_width=True):
                    show_user_guide()

    # 3-Column Card Grid
    col1, col2, col3 = st.columns([1, 1, 1], gap="medium")

    # =======================================================================
    # COLUMN 1: Card 1 (Source System Info) & Card 3 (Vendor Info)
    # =======================================================================
    with col1:
        with st.container(key="card_1", border=True):
            st.markdown(
                f'<div class="card-header card-header-blue">{CARD_ICONS["system"]}<span>1. Source System Information</span></div>',
                unsafe_allow_html=True,
            )
            with st.container(key="card_1_body"):
                sys_name = st.text_input(
                    "Source System Name :red[*]",
                    placeholder="e.g. GT-Nexus",
                    key="sys_name",
                )
                sys_short = st.text_input(
                    "Short Name / Abbreviation",
                    placeholder="e.g. GTN",
                    key="sys_short",
                )
                sys_desc = st.text_area(
                    "Description / What is it? :red[*]",
                    placeholder="Provide brief description about the system, its purpose and key functionality.",
                    height=106,
                    max_chars=500,
                    key="sys_desc",
                )
                st.markdown(
                    f'<div class="char-counter">{len(sys_desc)}/500</div>',
                    unsafe_allow_html=True,
                )
                sys_type = st.selectbox(
                    "System Type :red[*]",
                    options=[
                        "ERP",
                        "CRM",
                        "Supply Chain / Logistics",
                        "HR / Payroll",
                        "Financial / Accounting",
                        "Manufacturing / MES",
                        "SaaS Platform",
                        "Custom Application",
                        "Other",
                    ],
                    index=None,
                    placeholder="Select system type",
                    key="sys_type",
                )
                sys_crit = st.selectbox(
                    "Criticality",
                    options=[
                        "Tier 1 - Mission Critical",
                        "Tier 2 - Business Critical",
                        "Tier 3 - Operational",
                        "Tier 4 - Low",
                    ],
                    index=None,
                    placeholder="Select criticality",
                    key="sys_crit",
                )

        with st.container(key="card_3", border=True):
            st.markdown(
                f'<div class="card-header card-header-purple">{CARD_ICONS["vendor"]}<span>3. Vendor Information</span></div>',
                unsafe_allow_html=True,
            )
            with st.container(key="card_3_body"):
                vendor_name = st.text_input(
                    "Vendor Name :red[*]",
                    placeholder="e.g. GT Nexus",
                    key="vendor_name",
                )
                vendor_poc = st.text_input(
                    "Vendor Point of Contact (Name) :red[*]",
                    placeholder="Enter vendor contact name",
                    key="vendor_poc",
                )
                vendor_email = st.text_input(
                    "Vendor Point of Contact Email :red[*]",
                    placeholder="name@vendor.com",
                    key="vendor_email",
                )
                vendor_support = st.text_input(
                    "Vendor Support Contact (Optional)",
                    placeholder="Enter support email / distribution list",
                    key="vendor_support",
                )

    # =======================================================================
    # COLUMN 2: Card 2 (Business & Ownership) & Card 4 (Source Database)
    # =======================================================================
    with col2:
        with st.container(key="card_2", border=True):
            st.markdown(
                f'<div class="card-header card-header-green">{CARD_ICONS["business"]}<span>2. Business & Ownership Details</span></div>',
                unsafe_allow_html=True,
            )
            with st.container(key="card_2_body"):
                dept = st.selectbox(
                    "Internal Ecolab Department :red[*]",
                    options=[
                        "Supply Chain",
                        "Finance & Accounting",
                        "Global Commercial",
                        "Information Technology",
                        "Research, Development & Engineering",
                        "Human Resources",
                        "Manufacturing",
                        "Legal & Compliance",
                    ],
                    index=None,
                    placeholder="Select department",
                    key="dept",
                )
                biz_owner = st.text_input(
                    "Business Owner (Name)",
                    placeholder="Enter business owner name",
                    key="biz_owner",
                )
                biz_email = st.text_input(
                    "Business Owner Email",
                    placeholder="name@ecolab.com",
                    key="biz_email",
                )
                sme_name = st.text_input(
                    "Ecolab SME (Subject Matter Expert) :red[*]",
                    placeholder="Enter SME name",
                    key="sme_name",
                )
                sme_email = st.text_input(
                    "SME Email :red[*]",
                    placeholder="name@ecolab.com",
                    key="sme_email",
                )
                other_stakeholders = st.text_input(
                    "Other Internal Stakeholders",
                    placeholder="Enter names or email distribution list",
                    key="other_stakeholders",
                )

        with st.container(key="card_4", border=True):
            st.markdown(
                f'<div class="card-header card-header-amber">{CARD_ICONS["db"]}<span>4. Source Database Details</span></div>',
                unsafe_allow_html=True,
            )
            with st.container(key="card_4_body"):
                db_r1_c1, db_r1_c2 = st.columns(2, gap="small")
                with db_r1_c1:
                    db_type = st.selectbox(
                        "Database Type :red[*]",
                        options=[
                            "Oracle",
                            "SQL Server",
                            "PostgreSQL",
                            "MySQL",
                            "SAP HANA",
                            "IBM DB2",
                            "Snowflake",
                            "REST API / File",
                            "Other",
                        ],
                        index=None,
                        placeholder="Select database type",
                        key="db_type",
                    )
                with db_r1_c2:
                    db_name = st.text_input(
                        "Database Name :red[*]",
                        placeholder="e.g. GTNEXUS_PRD",
                        key="db_name",
                    )

                db_r2_c1, db_r2_c2 = st.columns(2, gap="small")
                with db_r2_c1:
                    db_host = st.text_input(
                        "Host / Server",
                        placeholder="e.g. gtnexus.ecolab.com",
                        key="db_host",
                    )
                with db_r2_c2:
                    db_port = st.text_input(
                        "Port (Optional)",
                        placeholder="e.g. 1521",
                        key="db_port",
                    )

                db_conn_details = st.text_area(
                    "Additional Connection Details (Optional)",
                    placeholder="e.g. SID, Service Name, Connection Method etc.",
                    height=78,
                    max_chars=500,
                    key="db_conn_details",
                )
                st.markdown(
                    f'<div class="char-counter">{len(db_conn_details)}/500</div>',
                    unsafe_allow_html=True,
                )

    # =======================================================================
    # COLUMN 3: Card 5 (Additional Info), Card 6 (Attachments), Note Card
    # =======================================================================
    with col3:
        with st.container(key="card_5", border=True):
            st.markdown(
                f'<div class="card-header card-header-blue">{CARD_ICONS["additional"]}<span>5. Additional Information</span></div>',
                unsafe_allow_html=True,
            )
            with st.container(key="card_5_body"):
                planned_ingestion = st.selectbox(
                    "Planned Data Ingestion",
                    options=[
                        "Batch - Daily",
                        "Batch - Hourly",
                        "Near Real-Time / CDC",
                        "Streaming",
                        "Ad-hoc / On-Demand",
                        "TBD",
                    ],
                    index=None,
                    placeholder="Select option",
                    key="planned_ingestion",
                )
                go_live_date = st.date_input(
                    "Expected Go-Live Date",
                    value=None,
                    format="MM/DD/YYYY",
                    key="go_live_date",
                )
                comments = st.text_area(
                    "Comments",
                    placeholder="Enter any additional information",
                    height=72,
                    max_chars=500,
                    key="comments",
                )
                st.markdown(
                    f'<div class="char-counter">{len(comments)}/500</div>',
                    unsafe_allow_html=True,
                )

        with st.container(key="card_6", border=True):
            st.markdown(
                f'<div class="card-header card-header-attach">{CARD_ICONS["attach"]}<span>Attachments (Optional)</span></div>',
                unsafe_allow_html=True,
            )
            with st.container(key="card_6_body"):
                uploaded_files = st.file_uploader(
                    "Attachments",
                    type=["pdf", "xlsx", "xls", "docx", "doc", "png", "jpg", "jpeg"],
                    accept_multiple_files=True,
                    label_visibility="collapsed",
                    key="attachments",
                )

        st.markdown(
            f"""
            <div class="note-card">
                <div class="note-card-icon">{CARD_ICONS["info"]}</div>
                <div>
                    <div class="note-card-title">Note:</div>
                    <div class="note-card-text">
                        The information provided will be stored in Snowflake and used to create related entries in ADO and ServiceNow as part of the onboarding process.
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =======================================================================
    # Bottom Action Buttons Row (Right Aligned)
    # =======================================================================
    st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
    _, cancel_col, save_col = st.columns([6.8, 0.85, 1.35], gap="small")

    with cancel_col:
        with st.container(key="btn_cancel"):
            st.button("Cancel", on_click=clear_form, use_container_width=True)

    with save_col:
        with st.container(key="btn_save"):
            save_clicked = st.button(
                "Save Source System",
                type="primary",
                use_container_width=True,
            )

    if save_clicked:
        required_fields = {
            "Source System Name": sys_name,
            "Description / What is it?": sys_desc,
            "System Type": sys_type,
            "Internal Ecolab Department": dept,
            "Ecolab SME (Subject Matter Expert)": sme_name,
            "SME Email": sme_email,
            "Vendor Name": vendor_name,
            "Vendor Point of Contact (Name)": vendor_poc,
            "Vendor Point of Contact Email": vendor_email,
            "Database Type": db_type,
            "Database Name": db_name,
        }
        missing = [label for label, val in required_fields.items() if not val or (isinstance(val, str) and not val.strip())]
        if missing:
            st.error(f"Please fill in all required fields: {', '.join(missing)}")
        else:
            st.success(f"Source system '{sys_name}' saved successfully!")
