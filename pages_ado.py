import streamlit as st
from styles import CARD_ICONS


def _clear_ado_form():
    keys_to_clear = [
        "ado_feat_id",
        "ado_feat_title",
        "ado_feat_desc",
        "ado_feat_type",
        "ado_priority",
        "ado_status",
        "ado_url",
        "ado_epic",
        "ado_story",
        "ado_task",
        "ado_source_sys",
        "ado_program",
        "ado_justification",
        "ado_target_date",
        "ado_actual_date",
        "ado_dependencies",
        "ado_notes",
        "ado_assigned_to",
        "ado_assigned_group",
        "ado_area_path",
        "ado_tags",
    ]
    select_keys = {
        "ado_feat_type",
        "ado_priority",
        "ado_status",
        "ado_source_sys",
        "ado_target_date",
        "ado_actual_date",
        "ado_assigned_to",
        "ado_assigned_group",
    }
    for k in keys_to_clear:
        if k in st.session_state:
            st.session_state[k] = None if k in select_keys else ""


def render_ado_page(show_user_guide):
    source_names = [s["name"] for s in st.session_state["source_systems"]]

    with st.container(key="page_body"):
        # Title Row
        with st.container(key="title_row"):
            title_col, guide_col = st.columns([6.5, 1.1], vertical_alignment="center")
            with title_col:
                st.markdown(
                    '<div class="page-title-block">'
                    '<div class="page-title-text">Add ADO Feature</div>'
                    '<div class="page-subtitle-text">Create a new Azure DevOps feature and link it to the respective source system. This information will be stored in Snowflake and used to track the feature status and related work.</div>'
                    "</div>",
                    unsafe_allow_html=True,
                )
            with guide_col:
                with st.container(key="btn_user_guide"):
                    if st.button("📖  View User Guide", use_container_width=True, key="guide_ado"):
                        show_user_guide()

        col1, col2, col3 = st.columns([1, 1, 1], gap="medium")

        # ===================================================================
        # COLUMN 1: Card 1 (Feature Information) & Card 4 (Additional Links)
        # ===================================================================
        with col1:
            with st.container(key="fcard_ado_1", border=True):
                st.markdown(
                    f'<div class="card-header card-header-blue">{CARD_ICONS["feature"]}<span>1. Feature Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_ado_1"):
                    feat_id = st.text_input(
                        "Feature ID :red[*]",
                        placeholder="e.g. FEATURE-1234",
                        key="ado_feat_id",
                    )
                    st.markdown('<div class="field-hint">Enter Azure DevOps Feature ID</div>', unsafe_allow_html=True)

                    feat_title = st.text_input(
                        "Feature Title :red[*]",
                        placeholder="Enter feature title / name",
                        key="ado_feat_title",
                    )

                    feat_desc = st.text_area(
                        "Description :red[*]",
                        placeholder="Provide brief description about the feature, objectives and scope.",
                        height=90,
                        max_chars=500,
                        key="ado_feat_desc",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(feat_desc)}/500</div>',
                        unsafe_allow_html=True,
                    )

                    st.selectbox(
                        "Feature Type",
                        options=[
                            "Data Ingestion",
                            "Data Integration",
                            "Schema Onboarding",
                            "Platform Modernization",
                            "Security & Access Control",
                            "Reporting & Analytics",
                        ],
                        index=None,
                        placeholder="Select feature type",
                        key="ado_feat_type",
                    )

                    r5_c1, r5_c2 = st.columns(2, gap="small")
                    with r5_c1:
                        st.selectbox(
                            "Priority",
                            options=["1 - Critical", "2 - High", "3 - Medium", "4 - Low"],
                            index=None,
                            placeholder="Select priority",
                            key="ado_priority",
                        )
                    with r5_c2:
                        st.selectbox(
                            "State / Status",
                            options=["New", "Active", "In Progress", "In Review", "Resolved", "Closed"],
                            index=None,
                            placeholder="Select current status",
                            key="ado_status",
                        )

            with st.container(key="fcard_ado_4", border=True):
                st.markdown(
                    f'<div class="card-header card-header-amber">{CARD_ICONS["link_amber"]}<span>4. Additional Links</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_ado_4"):
                    st.text_input(
                        "ADO Feature URL",
                        placeholder="https://dev.azure.com/...",
                        key="ado_url",
                    )
                    st.markdown('<div class="field-hint">Link to the feature in Azure DevOps</div>', unsafe_allow_html=True)

                    st.text_input(
                        "Related Epic (Optional)",
                        placeholder="e.g. EPIC-1234",
                        key="ado_epic",
                    )
                    st.text_input(
                        "Related User Story (Optional)",
                        placeholder="e.g. US-5678",
                        key="ado_story",
                    )
                    st.text_input(
                        "Related Task (Optional)",
                        placeholder="e.g. TASK-9012",
                        key="ado_task",
                    )

        # ===================================================================
        # COLUMN 2: Card 2 (Link to Source System) & Card 5 (Additional Info)
        # ===================================================================
        with col2:
            with st.container(key="fcard_ado_2", border=True):
                st.markdown(
                    f'<div class="card-header card-header-green">{CARD_ICONS["link_green"]}<span>2. Link to Source System</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_ado_2"):
                    source_sys = st.selectbox(
                        "Source System :red[*]",
                        options=source_names,
                        index=None,
                        placeholder="Select source system",
                        key="ado_source_sys",
                    )
                    st.markdown('<div class="field-hint">Select the related Tier 3 source system</div>', unsafe_allow_html=True)

                    st.text_input(
                        "Related Program / Initiative",
                        placeholder="e.g. Data Migration, Integration, Modernization",
                        key="ado_program",
                    )

                    justification = st.text_area(
                        "Business Justification",
                        placeholder="Enter business justification for this feature",
                        height=86,
                        max_chars=500,
                        key="ado_justification",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(justification)}/500</div>',
                        unsafe_allow_html=True,
                    )

                    st.date_input(
                        "Target Completion Date",
                        value=None,
                        format="MM/DD/YYYY",
                        key="ado_target_date",
                    )
                    st.date_input(
                        "Actual Completion Date (Optional)",
                        value=None,
                        format="MM/DD/YYYY",
                        key="ado_actual_date",
                    )

            with st.container(key="fcard_ado_5", border=True):
                st.markdown(
                    f'<div class="card-header card-header-rose">{CARD_ICONS["doc_rose"]}<span>5. Additional Information</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_ado_5"):
                    deps = st.text_area(
                        "Dependencies (Optional)",
                        placeholder="Enter any dependencies",
                        height=58,
                        max_chars=500,
                        key="ado_dependencies",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(deps)}/500</div>',
                        unsafe_allow_html=True,
                    )

                    notes = st.text_area(
                        "Notes / Comments",
                        placeholder="Enter additional notes or comments",
                        height=58,
                        max_chars=500,
                        key="ado_notes",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(notes)}/500</div>',
                        unsafe_allow_html=True,
                    )

                    with st.container(key="compact_attach_ado"):
                        st.file_uploader(
                            "Attachments (Optional)",
                            type=["pdf", "xlsx", "xls", "docx", "doc", "png", "jpg", "jpeg"],
                            accept_multiple_files=True,
                            label_visibility="visible",
                            key="ado_attachments",
                        )

        # ===================================================================
        # COLUMN 3: Card 3 (Ownership & Assignment) & Note Card
        # ===================================================================
        with col3:
            with st.container(key="fcard_ado_3", border=True):
                st.markdown(
                    f'<div class="card-header card-header-purple">{CARD_ICONS["ownership_purple"]}<span>3. Ownership & Assignment</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_ado_3"):
                    assigned_to = st.selectbox(
                        "Assigned To :red[*]",
                        options=[
                            "Vijayan, Baskar",
                            "Patel, Priya",
                            "Smith, Jordan",
                            "Chen, Wei",
                            "Garcia, Elena",
                        ],
                        index=None,
                        placeholder="Select team member",
                        key="ado_assigned_to",
                    )
                    st.selectbox(
                        "Assigned Group / Team",
                        options=[
                            "Data Engineering - Tier 3",
                            "Snowflake Platform Team",
                            "Enterprise Data Integration",
                            "Supply Chain Analytics",
                            "Cloud Security & Governance",
                        ],
                        index=None,
                        placeholder="Select team / group",
                        key="ado_assigned_group",
                    )
                    st.text_input(
                        "Created By",
                        value="Vijayan, Baskar",
                        disabled=True,
                        key="ado_created_by",
                    )
                    with st.container(key="date_ro_ado_created"):
                        st.text_input(
                            "Created Date",
                            value="Jan 20, 2025",
                            disabled=True,
                            key="ado_created_date",
                        )
                    with st.container(key="date_ro_ado_updated"):
                        st.text_input(
                            "Last Updated Date",
                            value="Jan 20, 2025",
                            disabled=True,
                            key="ado_updated_date",
                        )
                    st.text_input(
                        "Area Path (Optional)",
                        placeholder=r"e.g. Ecolab\Data & Analytics\Ingestion",
                        key="ado_area_path",
                    )
                    st.text_input(
                        "Tags (Optional)",
                        placeholder="Enter tags separated by comma (e.g. Snowflake, Ingestion, Tier3)",
                        key="ado_tags",
                    )

            st.markdown(
                f"""
                <div class="note-card" style="min-height: 184px;">
                    <div class="note-card-icon">{CARD_ICONS["info"]}</div>
                    <div>
                        <div class="note-card-title">Note:</div>
                        <div class="note-card-text">
                            <ul>
                                <li>Feature information can also be synced from Azure DevOps.</li>
                                <li>Ensure the feature is linked to the correct source system.</li>
                                <li>This information will be stored in Snowflake for tracking and reporting.</li>
                                <li>Use the ADO feature link to view the latest details in Azure DevOps.</li>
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
                st.button("Cancel", on_click=_clear_ado_form, use_container_width=True, key="cancel_ado")

        with save_col:
            with st.container(key="btn_save"):
                save_clicked = st.button(
                    "Save Feature",
                    type="primary",
                    use_container_width=True,
                    key="save_ado",
                )

        if save_clicked:
            required_fields = {
                "Feature ID": feat_id,
                "Feature Title": feat_title,
                "Description": feat_desc,
                "Source System": source_sys,
                "Assigned To": assigned_to,
            }
            missing = [lbl for lbl, val in required_fields.items() if not val or (isinstance(val, str) and not val.strip())]
            if missing:
                st.error(f"Please fill in all required fields: {', '.join(missing)}")
            else:
                feature_entry = f"{feat_id.strip()} - {feat_title.strip()}"
                if feature_entry not in st.session_state["ado_features"]:
                    st.session_state["ado_features"].append(feature_entry)
                st.success(f"ADO Feature '{feature_entry}' linked to '{source_sys}' and saved to Snowflake!")
