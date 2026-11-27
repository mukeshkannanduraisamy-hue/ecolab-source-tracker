import streamlit as st
from styles import CARD_ICONS


def _clear_snow_form():
    keys_to_clear = [
        "snow_ticket_type",
        "snow_ticket_num",
        "snow_short_desc",
        "snow_detail_desc",
        "snow_sec_domain",
        "snow_risk_cat",
        "snow_justification",
        "snow_source_sys",
        "snow_ado_feat",
        "snow_req_purpose",
        "snow_req_for",
        "snow_req_email",
        "snow_target_date",
        "snow_actual_date",
        "snow_comments",
        "snow_assign_grp",
        "snow_assigned_to",
        "snow_watch_list",
        "snow_priority",
        "snow_impact",
        "snow_urgency",
    ]
    select_keys = {
        "snow_ticket_type",
        "snow_sec_domain",
        "snow_risk_cat",
        "snow_source_sys",
        "snow_ado_feat",
        "snow_req_purpose",
        "snow_target_date",
        "snow_actual_date",
        "snow_assign_grp",
        "snow_assigned_to",
        "snow_priority",
        "snow_impact",
        "snow_urgency",
    }
    for k in keys_to_clear:
        if k in st.session_state:
            st.session_state[k] = None if k in select_keys else ""
    st.session_state["snow_req_sec_approval"] = "Yes"


def render_servicenow_page(show_user_guide):
    source_names = [s["name"] for s in st.session_state["source_systems"]]
    ado_options = list(st.session_state["ado_features"])

    with st.container(key="page_body"):
        # Title Row
        with st.container(key="title_row"):
            title_col, guide_col = st.columns([6.5, 1.1], vertical_alignment="center")
            with title_col:
                st.markdown(
                    '<div class="page-title-block">'
                    '<div class="page-title-text">Create / Link ServiceNow Ticket</div>'
                    '<div class="page-subtitle-text">Create a new ServiceNow demand / request or link an existing ticket for the source system. This information will be stored in Snowflake and used to track approvals and access requests.</div>'
                    "</div>",
                    unsafe_allow_html=True,
                )
            with guide_col:
                with st.container(key="btn_user_guide"):
                    if st.button("📖  View User Guide", use_container_width=True, key="guide_snow"):
                        show_user_guide()

        col1, col2, col3 = st.columns([1, 1, 1], gap="medium")

        # ===================================================================
        # COLUMN 1: Card 1 (Ticket Info) & Card 4 (Approval & Security Details)
        # ===================================================================
        with col1:
            with st.container(key="fcard_snow_1", border=True):
                st.markdown(
                    f'<div class="card-header card-header-blue">{CARD_ICONS["ticket"]}<span>1. Ticket Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_snow_1"):
                    ticket_type = st.selectbox(
                        "Ticket Type :red[*]",
                        options=["Request", "Demand", "Incident", "Change", "Access Request"],
                        index=None,
                        placeholder="Select ticket type",
                        key="snow_ticket_type",
                    )
                    st.markdown('<div class="field-hint">e.g. Request, Demand, Incident, Change</div>', unsafe_allow_html=True)

                    ticket_num = st.text_input(
                        "Ticket Number :red[*]",
                        placeholder="e.g. RITM0012345 / CHG0012345",
                        key="snow_ticket_num",
                    )
                    st.markdown('<div class="field-hint">Enter existing ticket number or leave blank to create new</div>', unsafe_allow_html=True)

                    short_desc = st.text_area(
                        "Short Description :red[*]",
                        placeholder="Enter short description for the request",
                        height=68,
                        max_chars=255,
                        key="snow_short_desc",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(short_desc)}/255</div>',
                        unsafe_allow_html=True,
                    )

                    detail_desc = st.text_area(
                        "Detailed Description :red[*]",
                        placeholder="Provide detailed information about the request, purpose and scope",
                        height=106,
                        max_chars=2000,
                        key="snow_detail_desc",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(detail_desc)}/2000</div>',
                        unsafe_allow_html=True,
                    )

            with st.container(key="fcard_snow_4", border=True):
                st.markdown(
                    f'<div class="card-header card-header-amber">{CARD_ICONS["gear_amber"]}<span>4. Approval & Security Details</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_snow_4"):
                    st.radio(
                        "Requires Security Approval? :red[*]",
                        options=["Yes", "No"],
                        horizontal=True,
                        key="snow_req_sec_approval",
                    )

                    st.selectbox(
                        "Security Domain",
                        options=[
                            "Network Access",
                            "Database Access",
                            "Application Access",
                            "Data Governance & PII",
                            "Cloud Infrastructure",
                        ],
                        index=None,
                        placeholder="Select security domain",
                        key="snow_sec_domain",
                    )
                    st.markdown('<div class="field-hint">e.g. Network Access, Database Access, Application Access</div>', unsafe_allow_html=True)

                    st.selectbox(
                        "Compliance / Risk Category",
                        options=["PII", "Financial", "Confidential", "Internal", "Public"],
                        index=None,
                        placeholder="Select category",
                        key="snow_risk_cat",
                    )
                    st.markdown('<div class="field-hint">e.g. PII, Financial, Confidential, Internal</div>', unsafe_allow_html=True)

                    biz_just = st.text_area(
                        "Business Justification",
                        placeholder="Enter business justification for this request",
                        height=112,
                        max_chars=500,
                        key="snow_justification",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(biz_just)}/500</div>',
                        unsafe_allow_html=True,
                    )

        # ===================================================================
        # COLUMN 2: Card 2 (Link to Source System) & Card 5 (Additional Info)
        # ===================================================================
        with col2:
            with st.container(key="fcard_snow_2", border=True):
                st.markdown(
                    f'<div class="card-header card-header-green">{CARD_ICONS["link_green"]}<span>2. Link to Source System</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_snow_2"):
                    source_sys = st.selectbox(
                        "Source System :red[*]",
                        options=source_names,
                        index=None,
                        placeholder="Select source system",
                        key="snow_source_sys",
                    )
                    st.markdown('<div class="field-hint">Select the related Tier 3 source system</div>', unsafe_allow_html=True)

                    st.selectbox(
                        "Related ADO Feature (Optional)",
                        options=ado_options,
                        index=None,
                        placeholder="Select ADO feature",
                        key="snow_ado_feat",
                    )
                    st.markdown('<div class="field-hint">Link to the related ADO feature</div>', unsafe_allow_html=True)

                    req_purpose = st.selectbox(
                        "Request Purpose :red[*]",
                        options=[
                            "Access Request",
                            "Security Approval",
                            "Infrastructure Setup",
                            "Firewall / Port Opening",
                            "Service Account Provisioning",
                        ],
                        index=None,
                        placeholder="Select purpose",
                        key="snow_req_purpose",
                    )
                    st.markdown('<div class="field-hint">e.g. Access Request, Security Approval, Infrastructure Setup</div>', unsafe_allow_html=True)

                    req_for = st.text_input(
                        "Requested For :red[*]",
                        placeholder="Enter name of the requestor",
                        key="snow_req_for",
                    )
                    st.markdown('<div class="field-hint">Person for whom the access/request is needed</div>', unsafe_allow_html=True)

                    req_email = st.text_input(
                        "Requested For Email :red[*]",
                        placeholder="name@ecolab.com",
                        key="snow_req_email",
                    )

            with st.container(key="fcard_snow_5", border=True):
                st.markdown(
                    f'<div class="card-header card-header-rose">{CARD_ICONS["link_rose"]}<span>5. Additional Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_snow_5"):
                    d_c1, d_c2 = st.columns(2, gap="small")
                    with d_c1:
                        st.date_input(
                            "Target Completion Date (Optional)",
                            value=None,
                            format="MM/DD/YYYY",
                            key="snow_target_date",
                        )
                    with d_c2:
                        st.date_input(
                            "Actual Completion Date (Optional)",
                            value=None,
                            format="MM/DD/YYYY",
                            key="snow_actual_date",
                        )

                    st.text_input(
                        "Current Status",
                        value="New",
                        disabled=True,
                        key="snow_current_status",
                    )

                    comments = st.text_area(
                        "Comments (Optional)",
                        placeholder="Enter additional comments",
                        height=68,
                        max_chars=500,
                        key="snow_comments",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(comments)}/500</div>',
                        unsafe_allow_html=True,
                    )

                    with st.container(key="compact_attach_snow"):
                        st.file_uploader(
                            "Attachments (Optional)",
                            type=["pdf", "xlsx", "xls", "docx", "doc", "png", "jpg", "jpeg"],
                            accept_multiple_files=True,
                            label_visibility="visible",
                            key="snow_attachments",
                        )

        # ===================================================================
        # COLUMN 3: Card 3 (Assignment & Ownership) & Note Card
        # ===================================================================
        with col3:
            with st.container(key="fcard_snow_3", border=True):
                st.markdown(
                    f'<div class="card-header card-header-purple">{CARD_ICONS["ownership_purple"]}<span>3. Assignment & Ownership</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_snow_3"):
                    st.text_input(
                        "Created By",
                        value="Vijayan, Baskar",
                        disabled=True,
                        key="snow_created_by",
                    )
                    with st.container(key="date_ro_snow_created"):
                        st.text_input(
                            "Created Date",
                            value="Jan 20, 2025",
                            disabled=True,
                            key="snow_created_date",
                        )
                    st.selectbox(
                        "Assignment Group (Optional)",
                        options=[
                            "Security",
                            "Infrastructure",
                            "DBA",
                            "Snowflake Platform Admin",
                            "Network Engineering",
                        ],
                        index=None,
                        placeholder="Select assignment group",
                        key="snow_assign_grp",
                    )
                    st.markdown('<div class="field-hint">e.g. Security, Infrastructure, DBA</div>', unsafe_allow_html=True)

                    st.selectbox(
                        "Assigned To (Optional)",
                        options=[
                            "Vijayan, Baskar",
                            "Patel, Priya",
                            "Smith, Jordan",
                            "Chen, Wei",
                            "Garcia, Elena",
                        ],
                        index=None,
                        placeholder="Select assignee",
                        key="snow_assigned_to",
                    )

                    st.text_input(
                        "Watch List (Optional)",
                        placeholder="Enter names or email addresses (comma separated)",
                        key="snow_watch_list",
                    )
                    st.markdown('<div class="field-hint">People to be notified on ticket updates</div>', unsafe_allow_html=True)

                    with st.container(key="snow_triage_row"):
                        p_c1, p_c2, p_c3 = st.columns(3, gap="small")
                        with p_c1:
                            st.selectbox(
                                "Priority",
                                options=["1 - Critical", "2 - High", "3 - Moderate", "4 - Low"],
                                index=None,
                                placeholder="Select priority",
                                key="snow_priority",
                            )
                        with p_c2:
                            st.selectbox(
                                "Impact",
                                options=["1 - High", "2 - Medium", "3 - Low"],
                                index=None,
                                placeholder="Select impact",
                                key="snow_impact",
                            )
                        with p_c3:
                            st.selectbox(
                                "Urgency",
                                options=["1 - High", "2 - Medium", "3 - Low"],
                                index=None,
                                placeholder="Select urgency",
                                key="snow_urgency",
                            )

            st.markdown(
                f"""
                <div class="note-card" style="min-height: 205px;">
                    <div class="note-card-icon">{CARD_ICONS["info"]}</div>
                    <div>
                        <div class="note-card-title">Note:</div>
                        <div class="note-card-text">
                            <ul>
                                <li>You can create a new ticket in ServiceNow or link an existing ticket.</li>
                                <li>Ensure the ticket is linked to the correct source system.</li>
                                <li>Track the approval status and related tasks in ServiceNow.</li>
                                <li>This information will be stored in Snowflake for tracking and reporting.</li>
                                <li>Use the ticket link to view the latest details in ServiceNow.</li>
                            </ul>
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
                st.button("Cancel", on_click=_clear_snow_form, use_container_width=True, key="cancel_snow")

        with save_col:
            with st.container(key="btn_save"):
                save_clicked = st.button(
                    "Save Ticket",
                    type="primary",
                    use_container_width=True,
                    key="save_snow",
                )

        if save_clicked:
            required_fields = {
                "Ticket Type": ticket_type,
                "Ticket Number": ticket_num,
                "Short Description": short_desc,
                "Detailed Description": detail_desc,
                "Source System": source_sys,
                "Request Purpose": req_purpose,
                "Requested For": req_for,
                "Requested For Email": req_email,
            }
            missing = [lbl for lbl, val in required_fields.items() if not val or (isinstance(val, str) and not val.strip())]
            if missing:
                st.error(f"Please fill in all required fields: {', '.join(missing)}")
            else:
                st.session_state["servicenow_tickets"].append(
                    {
                        "number": ticket_num.strip(),
                        "type": ticket_type,
                        "source": source_sys,
                        "purpose": req_purpose,
                        "status": "New",
                    }
                )
                st.success(f"ServiceNow Ticket '{ticket_num.strip()}' linked to '{source_sys}' and saved to Snowflake!")
