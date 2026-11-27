import streamlit as st
from urllib.parse import quote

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

NAV_ICON_SVGS = {
    "home": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
    "add": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="3"/><line x1="12" y1="8" x2="12" y2="16"/><line x1="8" y1="12" x2="16" y2="12"/></svg>',
    "sources": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>',
    "ado": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><line x1="9" y1="9" x2="17" y2="9"/><line x1="9" y1="13" x2="17" y2="13"/><line x1="9" y1="17" x2="14" y2="17"/><circle cx="6.5" cy="9" r="0.8" fill="black"/><circle cx="6.5" cy="13" r="0.8" fill="black"/><circle cx="6.5" cy="17" r="0.8" fill="black"/></svg>',
    "snow": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2"/><path d="M13 17v2"/><path d="M13 11v2"/></svg>',
    "data": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><path d="M9 15l2 2 4-4"/></svg>',
    "reports": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>',
}

CARD_ICONS = {
    "system": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#1d4ed8" xmlns="http://www.w3.org/2000/svg"><rect x="3" y="3" width="18" height="18" rx="3" fill="#1d4ed8"/><path d="M12 8V16M8 12H16" stroke="white" stroke-width="2.2" stroke-linecap="round"/></svg>',
    "feature": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2.5" fill="#eff6ff"/><rect x="7" y="8" width="4" height="4" rx="0.8" fill="#1d4ed8"/><line x1="14" y1="9" x2="18" y2="9"/><line x1="7" y1="15" x2="18" y2="15"/></svg>',
    "ticket": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#1d4ed8" xmlns="http://www.w3.org/2000/svg"><rect x="3" y="4" width="18" height="16" rx="2.5" fill="#1d4ed8"/><polygon points="12,7 13.6,10.3 17.2,10.8 14.6,13.3 15.2,16.9 12,15.2 8.8,16.9 9.4,13.3 6.8,10.8 10.4,10.3" fill="white"/></svg>',
    "business": '<svg width="17" height="17" viewBox="0 0 24 24" fill="#15803d" xmlns="http://www.w3.org/2000/svg"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/></svg>',
    "link_green": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#15803d" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
    "snowflake": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#15803d" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="2" x2="12" y2="22"/><line x1="2" y1="12" x2="22" y2="12"/><line x1="4.93" y1="4.93" x2="19.07" y2="19.07"/><line x1="19.07" y1="4.93" x2="4.93" y2="19.07"/><polyline points="9 5 12 8 15 5"/><polyline points="9 19 12 16 15 19"/><polyline points="5 9 8 12 5 15"/><polyline points="19 9 16 12 19 15"/></svg>',
    "vendor": '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#5b21b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/></svg>',
    "ownership_purple": '<svg width="17" height="17" viewBox="0 0 24 24" fill="#6d28d9" xmlns="http://www.w3.org/2000/svg"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/></svg>',
    "lock_purple": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#6d28d9" xmlns="http://www.w3.org/2000/svg"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3" fill="none" stroke="#6d28d9" stroke-width="2.2"/><circle cx="12" cy="15.5" r="1.4" fill="white"/></svg>',
    "db": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#b45309" xmlns="http://www.w3.org/2000/svg"><ellipse cx="12" cy="5.5" rx="8" ry="3"/><path d="M4 8.5v3.5c0 1.66 3.58 3 8 3s8-1.34 8-3V8.5c-1.72 1.14-4.67 1.8-8 1.8s-6.28-.66-8-1.8z"/><path d="M4 14.5V18c0 1.66 3.58 3 8 3s8-1.34 8-3v-3.5c-1.72 1.14-4.67 1.8-8 1.8s-6.28-.66-8-1.8z"/></svg>',
    "db_blue": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#1d4ed8" xmlns="http://www.w3.org/2000/svg"><ellipse cx="12" cy="5.5" rx="8" ry="3"/><path d="M4 8.5v3.5c0 1.66 3.58 3 8 3s8-1.34 8-3V8.5c-1.72 1.14-4.67 1.8-8 1.8s-6.28-.66-8-1.8z"/><path d="M4 14.5V18c0 1.66 3.58 3 8 3s8-1.34 8-3v-3.5c-1.72 1.14-4.67 1.8-8 1.8s-6.28-.66-8-1.8z"/></svg>',
    "link_amber": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
    "gear_amber": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#b45309" xmlns="http://www.w3.org/2000/svg"><path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58a.49.49 0 0 0 .12-.61l-1.92-3.32a.488.488 0 0 0-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94l-.36-2.54a.484.484 0 0 0-.48-.41h-3.84c-.24 0-.43.17-.47.41l-.36 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96c-.22-.08-.47 0-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.09.63-.09.94s.02.64.07.94l-2.03 1.58a.49.49 0 0 0-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.36 2.54c.05.24.24.41.48.41h3.84c.24 0 .44-.17.47-.41l.36-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z"/></svg>',
    "additional": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z" fill="#bfdbfe"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><line x1="10" y1="9" x2="8" y2="9"/></svg>',
    "doc_rose": '<svg width="16" height="16" viewBox="0 0 24 24" fill="#be123c" xmlns="http://www.w3.org/2000/svg"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"/></svg>',
    "link_rose": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#be123c" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
    "attach": '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21.44 11.05l-9.19 9.19a6 6 0 0 1-8.49-8.49l9.19-9.19a4 4 0 0 1 5.66 5.66l-9.2 9.19a2 2 0 0 1-2.83-2.83l8.49-8.48"/></svg>',
    "info": '<svg width="17" height="17" viewBox="0 0 24 24" fill="#1d4ed8" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="10"/><line x1="12" y1="11" x2="12" y2="16" stroke="white" stroke-width="2.2" stroke-linecap="round"/><circle cx="12" cy="7.5" r="1.25" fill="white"/></svg>',
    "check_green": '<svg width="15" height="15" viewBox="0 0 24 24" fill="#15803d" xmlns="http://www.w3.org/2000/svg"><circle cx="12" cy="12" r="10"/><polyline points="8.5 12.5 11 15 16 9.5" fill="none" stroke="white" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}


def _nav_icon_css():
    rules = []
    for icon_key, svg in NAV_ICON_SVGS.items():
        encoded = quote(svg)
        rules.append(
            f"""
            .st-key-nav_{icon_key} button::before {{
                content: "";
                display: inline-block;
                width: 15px;
                height: 15px;
                flex-shrink: 0;
                background-color: currentColor;
                -webkit-mask-image: url("data:image/svg+xml,{encoded}");
                mask-image: url("data:image/svg+xml,{encoded}");
                -webkit-mask-size: contain;
                mask-size: contain;
                -webkit-mask-repeat: no-repeat;
                mask-repeat: no-repeat;
                -webkit-mask-position: center;
                mask-position: center;
            }}
            """
        )
    return "\n".join(rules)


def inject_global_css(active_nav_key: str):
    cal_svg = quote(
        '<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>'
    )
    st.markdown(
        f"""
        <style>
        /* Hide Streamlit default chrome & sidebar top spacer */
        header[data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        [data-testid="stSidebarHeader"],
        [data-testid="stSidebarCollapseButton"],
        [data-testid="collapsedControl"],
        footer {{
            display: none !important;
            height: 0 !important;
            min-height: 0 !important;
            padding: 0 !important;
            margin: 0 !important;
        }}

        html, body, [class*="css"] {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        }}

        .stApp {{
            background-color: #f3f6fa !important;
        }}

        /* Main container flush to top and sides */
        .stMainBlockContainer,
        [data-testid="stMainBlockContainer"] {{
            padding-top: 0 !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
            padding-bottom: 0.5rem !important;
            max-width: 100% !important;
        }}

        [data-testid="stMainBlockContainer"] > div > div > [data-testid="stVerticalBlock"] {{
            gap: 0 !important;
        }}

        /* Sidebar styling */
        section[data-testid="stSidebar"] {{
            background-color: #eef2f6 !important;
            border-right: 1px solid #dde4ed !important;
            width: 210px !important;
            min-width: 210px !important;
            max-width: 210px !important;
        }}

        section[data-testid="stSidebar"] > div:first-child,
        [data-testid="stSidebarContent"],
        [data-testid="stSidebarUserContent"] {{
            padding: 0 !important;
            margin: 0 !important;
        }}

        [data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"] {{
            gap: 0 !important;
        }}

        .sidebar-logo-box {{
            height: 52px;
            background-color: #ffffff;
            border-bottom: 1px solid #dde4ed;
            display: flex;
            align-items: center;
            padding: 0 18px;
            margin-bottom: 10px;
        }}

        /* Interactive Sidebar Buttons styled identically to clean nav links */
        [class*="st-key-nav_"] {{
            padding: 0 10px !important;
            margin-bottom: 3px !important;
        }}

        [class*="st-key-nav_"] button {{
            display: flex !important;
            align-items: center !important;
            justify-content: flex-start !important;
            gap: 10px !important;
            width: 100% !important;
            padding: 7px 11px !important;
            min-height: 34px !important;
            height: 34px !important;
            border-radius: 6px !important;
            background-color: transparent !important;
            border: none !important;
            border-left: 3px solid transparent !important;
            color: #334155 !important;
            box-shadow: none !important;
            text-align: left !important;
            transition: background-color 0.15s ease !important;
        }}

        [class*="st-key-nav_"] button > div {{
            display: flex !important;
            justify-content: flex-start !important;
            text-align: left !important;
            width: auto !important;
            flex: 0 1 auto !important;
        }}

        [class*="st-key-nav_"] button p {{
            font-size: 13px !important;
            font-weight: 500 !important;
            margin: 0 !important;
            line-height: 1.2 !important;
            color: inherit !important;
        }}

        [class*="st-key-nav_"] button:hover {{
            background-color: #e2e8f0 !important;
            color: #0f172a !important;
        }}

        .st-key-nav_{active_nav_key} button {{
            background-color: #d6e6fb !important;
            color: #1e40af !important;
            border-left: 3px solid #1d4ed8 !important;
            padding-left: 8px !important;
        }}

        .st-key-nav_{active_nav_key} button p {{
            font-weight: 600 !important;
        }}

        .st-key-nav_{active_nav_key} button::before {{
            background-color: #1d4ed8 !important;
        }}

        {_nav_icon_css()}

        /* Top Header Bar */
        .top-header-bar {{
            height: 52px;
            background-color: #ffffff;
            border-bottom: 1px solid #dde4ed;
            padding: 0 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 10px;
        }}

        .top-header-left {{
            display: flex;
            flex-direction: column;
            justify-content: center;
        }}

        .top-header-title {{
            font-size: 15.5px;
            font-weight: 700;
            color: #0f172a;
            line-height: 1.2;
        }}

        .top-header-subtitle {{
            font-size: 11px;
            color: #64748b;
            margin-top: 2px;
        }}

        .top-header-right {{
            display: flex;
            align-items: center;
            gap: 14px;
        }}

        .header-search-box {{
            display: flex;
            align-items: center;
            gap: 8px;
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            padding: 0 10px;
            height: 30px;
            width: 265px;
        }}

        .header-search-box input {{
            border: none;
            outline: none;
            background: transparent;
            font-size: 12px;
            color: #1e293b;
            width: 100%;
        }}

        .header-search-box input::placeholder {{
            color: #94a3b8;
        }}

        .header-help-btn {{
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
        }}

        .header-user-chip {{
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        .header-avatar {{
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
        }}

        .header-user-info {{
            display: flex;
            flex-direction: column;
            line-height: 1.2;
        }}

        .header-user-name {{
            font-size: 12px;
            font-weight: 600;
            color: #0f172a;
        }}

        .header-user-role {{
            font-size: 10.5px;
            color: #64748b;
        }}

        /* Inner Page Content Wrapper */
        .st-key-page_body {{
            padding: 0 24px !important;
        }}

        .st-key-page_body > div {{
            gap: 0.45rem !important;
        }}

        /* Title Row Wrapper */
        .st-key-title_row {{
            margin-bottom: 4px !important;
            min-height: 44px !important;
        }}

        .st-key-title_row [data-testid="stMarkdownContainer"] {{
            margin-bottom: 0 !important;
        }}

        .page-title-block {{
            display: flex;
            flex-direction: column;
            gap: 2px;
            padding-bottom: 2px;
        }}

        .page-title-text {{
            font-size: 20px;
            font-weight: 700;
            color: #0f172a;
            line-height: 1.2;
            margin: 0;
        }}

        .page-subtitle-text {{
            font-size: 11.5px;
            color: #64748b;
            line-height: 1.3;
            margin: 0;
        }}

        /* View User Guide & Outlined Blue Buttons */
        .st-key-btn_user_guide button,
        .st-key-btn_all_envs button {{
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
        }}

        .st-key-btn_user_guide button:hover,
        .st-key-btn_all_envs button:hover {{
            background-color: #dbeafe !important;
            border-color: #93c5fd !important;
        }}

        /* Shared Card Containers */
        [class*="st-key-fcard_"] {{
            background-color: #ffffff !important;
            border: 1px solid #dce3ec !important;
            border-radius: 8px !important;
            padding: 0 !important;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04) !important;
            overflow: hidden !important;
            margin-bottom: 10px !important;
        }}

        [class*="st-key-fcard_"] [data-testid="stVerticalBlock"] {{
            gap: 0 !important;
        }}

        /* Page 1: Add New Source Card Heights */
        .st-key-fcard_src_1, .st-key-fcard_src_2 {{ min-height: 480px !important; }}
        .st-key-fcard_src_3, .st-key-fcard_src_4 {{ min-height: 338px !important; }}
        .st-key-fcard_src_5 {{ min-height: 338px !important; }}
        .st-key-fcard_src_6 {{ min-height: 200px !important; }}

        /* Page 2: Add ADO Feature Card Heights */
        .st-key-fcard_ado_1, .st-key-fcard_ado_2 {{ min-height: 505px !important; }}
        .st-key-fcard_ado_3 {{ min-height: 546px !important; }}
        .st-key-fcard_ado_4, .st-key-fcard_ado_5 {{ min-height: 419px !important; }}

        /* Page 3: ServiceNow Tickets Card Heights */
        .st-key-fcard_snow_1, .st-key-fcard_snow_2, .st-key-fcard_snow_3 {{ min-height: 545px !important; }}
        .st-key-fcard_snow_4, .st-key-fcard_snow_5 {{ min-height: 476px !important; }}

        /* Page 4: Data Availability Card Heights */
        .st-key-fcard_da_1, .st-key-fcard_da_2, .st-key-fcard_da_3 {{
            min-height: 396px !important;
        }}
        .st-key-fcard_da_4 {{
            margin-bottom: 10px !important;
        }}

        /* Card Header Banners */
        .card-header {{
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 7px 14px;
            font-size: 13px;
            font-weight: 700;
            border-bottom: 1px solid transparent;
        }}

        .card-header-col {{
            display: flex;
            flex-direction: column;
            gap: 1px;
        }}

        .card-header-sub {{
            font-size: 10.2px;
            font-weight: 500;
            opacity: 0.9;
            line-height: 1.2;
        }}

        .card-header-blue {{
            background-color: #dbeafe;
            color: #1e3a8a;
            border-bottom-color: #bfdbfe;
        }}

        .card-header-green {{
            background-color: #dcfce7;
            color: #166534;
            border-bottom-color: #bbf7d0;
        }}

        .card-header-purple {{
            background-color: #ede9fe;
            color: #4c1d95;
            border-bottom-color: #ddd6fe;
        }}

        .card-header-amber {{
            background-color: #fef3c7;
            color: #92400e;
            border-bottom-color: #fde68a;
        }}

        .card-header-rose {{
            background-color: #ffe4e6;
            color: #9f1239;
            border-bottom-color: #fecdd3;
        }}

        .card-header-attach {{
            background-color: #ffffff;
            color: #1d4ed8;
            border-bottom: 1px solid #e2e8f0;
            padding: 7px 14px;
            font-size: 13px;
        }}

        /* Prevent Streamlit default negative markdown margin from colliding with labels & boxes */
        [class*="st-key-fbody_"] [data-testid="stMarkdownContainer"],
        .st-key-da_schema_box [data-testid="stMarkdownContainer"],
        .st-key-da_theader [data-testid="stMarkdownContainer"],
        [class*="st-key-da_trow_"] [data-testid="stMarkdownContainer"],
        .st-key-da_sec5_header [data-testid="stMarkdownContainer"] {{
            margin-bottom: 0 !important;
        }}

        /* Consistent Card Body Padding */
        [class*="st-key-fbody_"] {{
            padding: 11px 14px 14px 14px !important;
        }}

        /* Compact 3-column Selectbox inner padding (ServiceNow Priority/Impact/Urgency) */
        .st-key-snow_triage_row [data-testid="stHorizontalBlock"] {{
            gap: 0.25rem !important;
        }}
        .st-key-snow_triage_row [data-testid="stSelectbox"] div[data-baseweb="select"] > div {{
            font-size: 9.8px !important;
            padding-left: 5px !important;
            padding-right: 1px !important;
        }}
        .st-key-snow_triage_row [data-testid="stSelectbox"] div[data-baseweb="select"] > div > div {{
            padding-left: 0 !important;
            padding-right: 0 !important;
        }}
        .st-key-snow_triage_row [data-testid="stSelectbox"] svg {{
            width: 12px !important;
            height: 12px !important;
            margin-left: -4px !important;
        }}
        .st-key-fbody_da_3 input::placeholder {{
            font-size: 10.3px !important;
        }}

        /* Standardized Gap ABOVE each input box / label (10px) and BELOW label (6px) */
        [data-testid="stWidgetLabel"] {{
            min-height: unset !important;
            margin-top: 10px !important;
            margin-bottom: 6px !important;
            padding-bottom: 0 !important;
        }}

        /* First field in each card body has no redundant top margin */
        [class*="st-key-fbody_"] [data-testid="stElementContainer"]:first-child [data-testid="stWidgetLabel"],
        [class*="st-key-fbody_"] [data-testid="stLayoutWrapper"]:first-child [data-testid="stWidgetLabel"] {{
            margin-top: 1px !important;
        }}

        /* Ensure nested columns in 2nd+ rows always retain exact 10px top gap */
        [class*="st-key-fbody_"] [data-testid="stLayoutWrapper"]:not(:first-child) [data-testid="stWidgetLabel"] {{
            margin-top: 10px !important;
        }}

        [class*="st-key-fbody_"] [data-testid="stHorizontalBlock"] {{
            gap: 0.6rem !important;
        }}

        [data-testid="stWidgetLabel"] p {{
            font-size: 11.5px !important;
            font-weight: 600 !important;
            color: #1e293b !important;
            margin-bottom: 0 !important;
            line-height: 1.25 !important;
        }}

        /* Helper caption directly under inputs */
        .field-hint {{
            font-size: 10.3px;
            color: #64748b;
            margin-top: 3px;
            margin-bottom: 0;
            line-height: 1.25;
        }}

        /* Crisp White Inputs, Selectboxes & Date Input */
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
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div > div {{
            background-color: #ffffff !important;
        }}

        /* Disabled Readonly Fields (Created By, Created Date, Current Status) */
        [data-testid="stTextInput"] div[data-baseweb="input"]:has(input:disabled),
        [data-testid="stTextInput"] div[data-baseweb="base-input"]:has(input:disabled),
        [data-testid="stTextInput"] input:disabled {{
            background-color: #f1f5f9 !important;
            color: #475569 !important;
            -webkit-text-fill-color: #475569 !important;
            cursor: default !important;
        }}

        /* Readonly Date Display with Right Calendar Icon */
        [class*="st-key-date_ro_"] div[data-baseweb="input"] {{
            background-color: #f1f5f9 !important;
            background-image: url("data:image/svg+xml,{cal_svg}") !important;
            background-repeat: no-repeat !important;
            background-position: right 9px center !important;
            background-size: 14px 14px !important;
        }}

        [class*="st-key-date_ro_"] input:disabled {{
            padding-right: 28px !important;
        }}

        [data-testid="stTextInput"] div[data-baseweb="input"],
        [data-testid="stDateInput"] div[data-baseweb="input"],
        [data-testid="stTextArea"] div[data-baseweb="textarea"],
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div {{
            border: 1px solid #cbd5e1 !important;
            border-radius: 5px !important;
        }}

        [data-testid="stTextInput"] div[data-baseweb="input"],
        [data-testid="stTextInput"] div[data-baseweb="base-input"],
        [data-testid="stDateInput"] div[data-baseweb="input"],
        [data-testid="stDateInput"] div[data-baseweb="base-input"] {{
            height: 30px !important;
            min-height: 30px !important;
        }}

        [data-testid="stTextInput"] input,
        [data-testid="stDateInput"] input {{
            border: none !important;
            height: 28px !important;
            min-height: 28px !important;
            font-size: 11.5px !important;
            color: #1e293b !important;
            padding: 2px 9px !important;
        }}

        [data-testid="stTextArea"] textarea {{
            border: none !important;
            font-size: 11.5px !important;
            color: #1e293b !important;
            padding: 5px 9px 18px 9px !important;
            line-height: 1.32 !important;
        }}

        [data-testid="stSelectbox"] div[data-baseweb="select"] > div {{
            min-height: 30px !important;
            height: 30px !important;
            font-size: 11.5px !important;
        }}

        input::placeholder,
        textarea::placeholder {{
            color: #94a3b8 !important;
            opacity: 1 !important;
            font-size: 11.3px !important;
        }}

        /* Radio buttons compact styling */
        [data-testid="stRadio"] div[role="radiogroup"] {{
            gap: 16px !important;
            padding-top: 2px !important;
            padding-bottom: 2px !important;
        }}

        [data-testid="stRadio"] label p {{
            font-size: 11.5px !important;
            color: #1e293b !important;
            font-weight: 500 !important;
        }}

        /* Character counter inside textarea bottom-right */
        .char-counter {{
            text-align: right;
            font-size: 10px;
            color: #64748b;
            margin-top: -20px;
            margin-right: 12px;
            position: relative;
            z-index: 5;
            pointer-events: none;
            height: 14px;
            line-height: 14px;
            margin-bottom: 2px;
        }}

        [data-testid="InputInstructions"] {{
            display: none !important;
        }}

        /* Standard File Uploader Dropzone (Page 1 Card 6) */
        [data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {{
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
        }}

        [data-testid="stFileUploaderDropzone"] > div,
        [data-testid="stFileUploaderDropzone"] button {{
            opacity: 0 !important;
            position: relative !important;
            z-index: 2 !important;
        }}

        [data-testid="stFileUploaderDropzone"]::before {{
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
        }}

        [data-testid="stFileUploaderDropzone"]::after {{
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
        }}

        /* Compact Uploader inside Card 5 (Pages 2 & 3) */
        [class*="st-key-compact_attach"] [data-testid="stFileUploaderDropzone"] {{
            min-height: 104px !important;
            height: 104px !important;
            background-position: center 8px !important;
            background-size: 24px 24px !important;
        }}
        [class*="st-key-compact_attach"] [data-testid="stFileUploaderDropzone"]::before {{
            top: 36px;
            font-size: 11.5px;
        }}
        [class*="st-key-compact_attach"] [data-testid="stFileUploaderDropzone"]::after {{
            top: 52px;
            font-size: 9.8px;
            line-height: 1.35;
        }}

        /* Note Callout Card */
        .note-card {{
            background-color: #eaf2fe;
            border: 1px solid #bfdbfe;
            border-radius: 8px;
            padding: 11px 13px;
            display: flex;
            align-items: flex-start;
            gap: 9px;
        }}

        .note-card-icon {{
            flex-shrink: 0;
            margin-top: 1px;
        }}

        .note-card-title {{
            font-size: 12.5px;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 4px;
        }}

        .note-card-text {{
            font-size: 11.1px;
            color: #334155;
            line-height: 1.42;
        }}

        .note-card ul {{
            margin: 2px 0 0 0;
            padding-left: 16px;
        }}

        .note-card li {{
            margin-bottom: 3px;
            font-size: 11px;
            color: #334155;
            line-height: 1.36;
        }}

        /* Bottom & Inline Action Buttons */
        .st-key-btn_cancel button,
        .st-key-da_clear_btn button {{
            background-color: #ffffff !important;
            color: #334155 !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 6px !important;
            font-size: 12px !important;
            font-weight: 600 !important;
            height: 32px !important;
            min-height: 32px !important;
            width: 100% !important;
        }}

        .st-key-btn_cancel button {{
            background-color: #e2e8f0 !important;
            height: 34px !important;
            min-height: 34px !important;
            font-size: 12.5px !important;
        }}

        .st-key-btn_cancel button:hover,
        .st-key-da_clear_btn button:hover {{
            background-color: #cbd5e1 !important;
        }}

        .st-key-btn_save button,
        .st-key-da_test_btn button,
        .st-key-da_fetch_btn button {{
            background-color: #0b66e4 !important;
            color: #ffffff !important;
            border: 1px solid #0b66e4 !important;
            border-radius: 6px !important;
            font-size: 11.5px !important;
            font-weight: 600 !important;
            height: 32px !important;
            min-height: 32px !important;
            width: 100% !important;
            white-space: nowrap !important;
            padding: 0 8px !important;
        }}

        .st-key-da_fetch_btn {{
            margin-bottom: 8px !important;
        }}

        .st-key-btn_save button {{
            height: 34px !important;
            min-height: 34px !important;
            font-size: 12.5px !important;
        }}

        .st-key-btn_save button:hover,
        .st-key-da_test_btn button:hover,
        .st-key-da_fetch_btn button:hover {{
            background-color: #0952b8 !important;
            border-color: #0952b8 !important;
        }}

        /* Data Availability: Environment Tabs Row */
        [class*="st-key-envtab_"] button {{
            background: transparent !important;
            border: none !important;
            border-bottom: 2px solid #e2e8f0 !important;
            border-radius: 0 !important;
            color: #64748b !important;
            font-size: 11.5px !important;
            font-weight: 600 !important;
            height: 28px !important;
            min-height: 28px !important;
            padding: 0 !important;
            box-shadow: none !important;
        }}

        [class*="st-key-envtab_"].is-active-tab button,
        [class*="st-key-envtab_"] button[kind="primary"] {{
            color: #1d4ed8 !important;
            border-bottom: 2px solid #1d4ed8 !important;
            background: transparent !important;
        }}

        /* Data Availability: Refresh Button inside Section 5 Header */
        .st-key-da_refresh_btn button {{
            background-color: #ffffff !important;
            color: #334155 !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 5px !important;
            font-size: 11.5px !important;
            font-weight: 600 !important;
            height: 26px !important;
            min-height: 26px !important;
            padding: 0 10px !important;
        }}
        .st-key-da_refresh_btn button:hover {{
            background-color: #f1f5f9 !important;
        }}

        /* Data Availability: Left Schema Panel & Buttons */
        .st-key-da_schema_box {{
            border: 1px solid #e2e8f0 !important;
            border-radius: 6px !important;
            background-color: #f8fafc !important;
            padding: 10px !important;
        }}

        [class*="st-key-schema_item_"] button {{
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            width: 100% !important;
            background-color: #ffffff !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 5px !important;
            padding: 6px 10px !important;
            height: 30px !important;
            min-height: 30px !important;
            margin-bottom: 4px !important;
            color: #334155 !important;
            box-shadow: none !important;
        }}

        [class*="st-key-schema_item_"] button p {{
            font-size: 11.5px !important;
            font-weight: 500 !important;
            width: 100% !important;
            display: flex !important;
            justify-content: space-between !important;
        }}

        [class*="st-key-schema_item_"] button[kind="primary"] {{
            background-color: #dbeafe !important;
            border: 1px solid #93c5fd !important;
            color: #1e3a8a !important;
        }}

        [class*="st-key-schema_item_"] button[kind="primary"] p {{
            font-weight: 700 !important;
        }}

        /* Data Availability: Section 5 Seamless Header & Native Row Grid */
        .st-key-da_sec5_header {{
            background-color: #dbeafe !important;
            border-bottom: 1px solid #bfdbfe !important;
            padding: 6px 14px !important;
        }}

        .st-key-da_theader {{
            background-color: #f1f5f9 !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 5px 5px 0 0 !important;
            padding: 5px 10px !important;
        }}

        .da-th-text {{
            font-size: 11px;
            font-weight: 700;
            color: #334155;
            line-height: 20px;
        }}

        [class*="st-key-da_trow_"] {{
            border-left: 1px solid #e2e8f0 !important;
            border-right: 1px solid #e2e8f0 !important;
            border-bottom: 1px solid #e2e8f0 !important;
            padding: 1px 10px !important;
            background-color: #ffffff !important;
        }}

        [class*="st-key-da_trow_"]:hover {{
            background-color: #f8fafc !important;
        }}

        .st-key-da_theader [data-testid="stHorizontalBlock"],
        [class*="st-key-da_trow_"] [data-testid="stHorizontalBlock"] {{
            gap: 0.4rem !important;
        }}

        .da-cell-text {{
            font-size: 11.2px;
            color: #1e293b;
            line-height: 28px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}

        .da-cell-muted {{
            font-size: 11.2px;
            color: #475569;
            line-height: 28px;
        }}

        [class*="st-key-preview_row_"] button {{
            background: transparent !important;
            border: none !important;
            color: #1d4ed8 !important;
            font-size: 11.2px !important;
            font-weight: 600 !important;
            height: 26px !important;
            min-height: 26px !important;
            padding: 0 4px !important;
            box-shadow: none !important;
        }}

        [class*="st-key-preview_row_"] button:hover {{
            text-decoration: underline !important;
            background-color: #eff6ff !important;
        }}

        /* Pagination Buttons */
        [class*="st-key-pg_"] button {{
            height: 26px !important;
            min-height: 26px !important;
            padding: 0 8px !important;
            font-size: 11.2px !important;
            font-weight: 600 !important;
            border-radius: 5px !important;
            border: 1px solid #cbd5e1 !important;
            background-color: #ffffff !important;
            color: #334155 !important;
        }}

        [class*="st-key-pg_"] button[kind="primary"] {{
            background-color: #0b66e4 !important;
            border-color: #0b66e4 !important;
            color: #ffffff !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
