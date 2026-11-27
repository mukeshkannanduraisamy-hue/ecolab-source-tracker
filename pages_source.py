import streamlit as st
from styles import CARD_ICONS


def _clear_source_form():
    keys_to_clear = [
        "src_sys_name",
        "src_sys_short",
        "src_sys_desc",
        "src_sys_type",
        "src_sys_crit",
        "src_dept",
        "src_biz_owner",
        "src_biz_email",
        "src_sme_name",
        "src_sme_email",
        "src_other_stakeholders",
        "src_vendor_name",
        "src_vendor_poc",
        "src_vendor_email",
        "src_vendor_support",
        "src_db_type",
        "src_db_name",
        "src_db_host",
        "src_db_port",
        "src_db_conn_details",
        "src_planned_ingestion",
        "src_go_live_date",
        "src_comments",
    ]
    select_keys = {
        "src_sys_type",
        "src_sys_crit",
        "src_dept",
        "src_db_type",
        "src_planned_ingestion",
        "src_go_live_date",
    }
    for k in keys_to_clear:
        if k in st.session_state:
            st.session_state[k] = None if k in select_keys else ""


def render_source_page(show_user_guide):
    with st.container(key="page_body"):
        with st.container(key="title_row"):
            title_col, guide_col = st.columns([6.5, 1.1], vertical_alignment="center")
            with title_col:
                st.markdown(
                    '<div class="page-title-block">'
                    '<div class="page-title-text">Add New Source System</div>'
                    '<div class="page-subtitle-text">Provide details about the Tier 3 source system. This information will be stored in Snowflake and used to track ADO features, ServiceNow approvals and data availability.</div>'
                    "</div>",
                    unsafe_allow_html=True,
                )
            with guide_col:
                with st.container(key="btn_user_guide"):
                    if st.button("📖  View User Guide", use_container_width=True, key="guide_src"):
                        show_user_guide()

        col1, col2, col3 = st.columns([1, 1, 1], gap="medium")

        # COLUMN 1: Card 1 (Source System Info) & Card 3 (Vendor Info)
        with col1:
            with st.container(key="fcard_src_1", border=True):
                st.markdown(
                    f'<div class="card-header card-header-blue">{CARD_ICONS["system"]}<span>1. Source System Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_src_1"):
                    sys_name = st.text_input(
                        "Source System Name :red[*]",
                        placeholder="e.g. GT-Nexus",
                        key="src_sys_name",
                    )
                    sys_short = st.text_input(
                        "Short Name / Abbreviation",
                        placeholder="e.g. GTN",
                        key="src_sys_short",
                    )
                    sys_desc = st.text_area(
                        "Description / What is it? :red[*]",
                        placeholder="Provide brief description about the system, its purpose and key functionality.",
                        height=106,
                        max_chars=500,
                        key="src_sys_desc",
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
                        key="src_sys_type",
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
                        key="src_sys_crit",
                    )

            with st.container(key="fcard_src_3", border=True):
                st.markdown(
                    f'<div class="card-header card-header-purple">{CARD_ICONS["vendor"]}<span>3. Vendor Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_src_3"):
                    vendor_name = st.text_input(
                        "Vendor Name :red[*]",
                        placeholder="e.g. GT Nexus",
                        key="src_vendor_name",
                    )
                    vendor_poc = st.text_input(
                        "Vendor Point of Contact (Name) :red[*]",
                        placeholder="Enter vendor contact name",
                        key="src_vendor_poc",
                    )
                    vendor_email = st.text_input(
                        "Vendor Point of Contact Email :red[*]",
                        placeholder="name@vendor.com",
                        key="src_vendor_email",
                    )
                    vendor_support = st.text_input(
                        "Vendor Support Contact (Optional)",
                        placeholder="Enter support email / distribution list",
                        key="src_vendor_support",
                    )

        # COLUMN 2: Card 2 (Business & Ownership) & Card 4 (Source Database)
        with col2:
            with st.container(key="fcard_src_2", border=True):
                st.markdown(
                    f'<div class="card-header card-header-green">{CARD_ICONS["business"]}<span>2. Business & Ownership Details</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_src_2"):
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
                        key="src_dept",
                    )
                    st.text_input(
                        "Business Owner (Name)",
                        placeholder="Enter business owner name",
                        key="src_biz_owner",
                    )
                    st.text_input(
                        "Business Owner Email",
                        placeholder="name@ecolab.com",
                        key="src_biz_email",
                    )
                    sme_name = st.text_input(
                        "Ecolab SME (Subject Matter Expert) :red[*]",
                        placeholder="Enter SME name",
                        key="src_sme_name",
                    )
                    sme_email = st.text_input(
                        "SME Email :red[*]",
                        placeholder="name@ecolab.com",
                        key="src_sme_email",
                    )
                    st.text_input(
                        "Other Internal Stakeholders",
                        placeholder="Enter names or email distribution list",
                        key="src_other_stakeholders",
                    )

            with st.container(key="fcard_src_4", border=True):
                st.markdown(
                    f'<div class="card-header card-header-amber">{CARD_ICONS["db"]}<span>4. Source Database Details</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_src_4"):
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
                            key="src_db_type",
                        )
                    with db_r1_c2:
                        db_name = st.text_input(
                            "Database Name :red[*]",
                            placeholder="e.g. GTNEXUS_PRD",
                            key="src_db_name",
                        )

                    db_r2_c1, db_r2_c2 = st.columns(2, gap="small")
                    with db_r2_c1:
                        db_host = st.text_input(
                            "Host / Server",
                            placeholder="e.g. gtnexus.ecolab.com",
                            key="src_db_host",
                        )
                    with db_r2_c2:
                        db_port = st.text_input(
                            "Port (Optional)",
                            placeholder="e.g. 1521",
                            key="src_db_port",
                        )

                    db_conn_details = st.text_area(
                        "Additional Connection Details (Optional)",
                        placeholder="e.g. SID, Service Name, Connection Method etc.",
                        height=78,
                        max_chars=500,
                        key="src_db_conn_details",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(db_conn_details)}/500</div>',
                        unsafe_allow_html=True,
                    )

        # COLUMN 3: Card 5 (Additional Info), Card 6 (Attachments), Note Card
        with col3:
            with st.container(key="fcard_src_5", border=True):
                st.markdown(
                    f'<div class="card-header card-header-blue">{CARD_ICONS["additional"]}<span>5. Additional Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_src_5"):
                    st.selectbox(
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
                        key="src_planned_ingestion",
                    )
                    st.date_input(
                        "Expected Go-Live Date",
                        value=None,
                        format="MM/DD/YYYY",
                        key="src_go_live_date",
                    )
                    comments = st.text_area(
                        "Comments",
                        placeholder="Enter any additional information",
                        height=72,
                        max_chars=500,
                        key="src_comments",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(comments)}/500</div>',
                        unsafe_allow_html=True,
                    )

            with st.container(key="fcard_src_6", border=True):
                st.markdown(
                    f'<div class="card-header card-header-attach">{CARD_ICONS["attach"]}<span>Attachments (Optional)</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_src_6"):
                    st.file_uploader(
                        "Attachments",
                        type=["pdf", "xlsx", "xls", "docx", "doc", "png", "jpg", "jpeg"],
                        accept_multiple_files=True,
                        label_visibility="collapsed",
                        key="src_attachments",
                    )

            st.markdown(
                f"""
                <div class="note-card" style="min-height: 94px;">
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

        # Bottom Action Buttons Row
        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
        _, cancel_col, save_col = st.columns([6.8, 0.85, 1.35], gap="small")

        with cancel_col:
            with st.container(key="btn_cancel"):
                st.button("Cancel", on_click=_clear_source_form, use_container_width=True, key="cancel_src")

        with save_col:
            with st.container(key="btn_save"):
                save_clicked = st.button(
                    "Save Source System",
                    type="primary",
                    use_container_width=True,
                    key="save_src",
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
            missing = [lbl for lbl, val in required_fields.items() if not val or (isinstance(val, str) and not val.strip())]
            if missing:
                st.error(f"Please fill in all required fields: {', '.join(missing)}")
            else:
                existing_names = {s["name"] for s in st.session_state["source_systems"]}
                if sys_name.strip() not in existing_names:
                    st.session_state["source_systems"].append(
                        {
                            "name": sys_name.strip(),
                            "short": sys_short.strip(),
                            "desc": sys_desc.strip(),
                            "type": sys_type,
                            "criticality": st.session_state.get("src_sys_crit") or "Tier 3 - Operational",
                            "dept": dept,
                            "db_type": db_type,
                            "db_name": db_name.strip(),
                            "host": db_host.strip(),
                            "port": db_port.strip(),
                        }
                    )
                st.success(f"Source system '{sys_name.strip()}' saved to Snowflake successfully!")
