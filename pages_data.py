import math
from datetime import datetime
import streamlit as st
from styles import CARD_ICONS
from mock_data import SCHEMAS_CATALOG, SNOWFLAKE_ENV_DEFAULTS, get_sample_rows_for_table


@st.dialog("Snowflake Table Data Preview", width="large")
def _show_table_preview(env: str, database: str, schema_name: str, table_name: str, row_count: str, size_mb: str):
    st.markdown(
        f"**Environment:** `{env}` &nbsp;|&nbsp; **Object:** `{database}.{schema_name}.{table_name}` "
        f"&nbsp;|&nbsp; **Total Rows:** `{row_count}` &nbsp;|&nbsp; **Size:** `{size_mb} MB`"
    )
    rows = get_sample_rows_for_table(schema_name, table_name, env)
    st.dataframe(rows, use_container_width=True, hide_index=True)
    st.caption("Showing top 5 sample records fetched via Snowflake metadata preview.")


@st.dialog("All Snowflake Environments Summary", width="large")
def _show_all_environments(source_name: str):
    st.markdown(f"**Configured Snowflake Environments for `{source_name}`**")
    summary_rows = []
    total_tables = sum(v["count"] for v in SCHEMAS_CATALOG.values())
    for env_key in ["DEV", "TEST", "PRD"]:
        cfg = SNOWFLAKE_ENV_DEFAULTS[env_key]
        db_val = st.session_state.get(f"da_db_{env_key}", cfg["database"])
        wh_val = st.session_state.get(f"da_wh_{env_key}", cfg["warehouse"])
        role_val = st.session_state.get(f"da_role_{env_key}", cfg["role"])
        conn_val = st.session_state.get(f"da_conn_name_{env_key}", cfg["conn_name"])
        summary_rows.append(
            {
                "Environment": env_key,
                "Database": db_val,
                "Warehouse": wh_val,
                "Role": role_val,
                "Connection": conn_val,
                "Schemas": len(SCHEMAS_CATALOG),
                "Tables": total_tables,
                "Last Refreshed": st.session_state["sf_last_refreshed"].get(env_key, cfg["last_refreshed"]),
            }
        )
    st.dataframe(summary_rows, use_container_width=True, hide_index=True)


def _switch_env(new_env: str):
    st.session_state["sf_active_env"] = new_env
    st.session_state["sf_table_page"] = 1


def _render_env_tabs(prefix: str):
    active_env = st.session_state["sf_active_env"]
    t_c1, t_c2, t_c3 = st.columns(3, gap="small")
    for col, env_key in zip([t_c1, t_c2, t_c3], ["DEV", "TEST", "PRD"]):
        with col:
            is_active = active_env == env_key
            extra_cls = "is-active-tab" if is_active else ""
            with st.container(key=f"envtab_{prefix}_{env_key}"):
                if is_active:
                    st.markdown(
                        '<style>'
                        f'.st-key-envtab_{prefix}_{env_key} button {{ color: #1d4ed8 !important; border-bottom: 2px solid #1d4ed8 !important; }}'
                        '</style>',
                        unsafe_allow_html=True,
                    )
                if st.button(
                    env_key,
                    key=f"btn_{prefix}_{env_key}",
                    type="primary" if is_active else "secondary",
                    use_container_width=True,
                ):
                    _switch_env(env_key)
                    st.rerun()


def render_data_availability_page(show_user_guide):
    sources = st.session_state["source_systems"]
    source_names = [s["name"] for s in sources]
    active_env = st.session_state["sf_active_env"]
    env_defaults = SNOWFLAKE_ENV_DEFAULTS[active_env]

    with st.container(key="page_body"):
        # Title Row
        with st.container(key="title_row"):
            title_col, guide_col = st.columns([6.5, 1.1], vertical_alignment="center")
            with title_col:
                st.markdown(
                    '<div class="page-title-block">'
                    '<div class="page-title-text">Snowflake Data Availability</div>'
                    '<div class="page-subtitle-text">Capture Snowflake connection details for DEV, TEST and PRD environments. Fetch and view schemas, tables and row counts to validate data availability.</div>'
                    "</div>",
                    unsafe_allow_html=True,
                )
            with guide_col:
                with st.container(key="btn_user_guide"):
                    if st.button("📖  View User Guide", use_container_width=True, key="guide_da"):
                        show_user_guide()

        # ===================================================================
        # TOP ROW: 4 Cards matching screenshot proportions
        # ===================================================================
        c1, c2, c3, c4 = st.columns([0.98, 1.24, 0.96, 0.84], gap="small")

        # Card 1: 1. Select Source System
        with c1:
            with st.container(key="fcard_da_1", border=True):
                st.markdown(
                    f'<div class="card-header card-header-blue">{CARD_ICONS["db_blue"]}<span>1. Select Source System</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_da_1"):
                    selected_src = st.selectbox(
                        "Source System :red[*]",
                        options=source_names,
                        index=0,
                        key="da_source_system",
                    )
                    src_obj = next((s for s in sources if s["name"] == selected_src), sources[0])

                    db_types = [
                        "Oracle",
                        "SQL Server",
                        "PostgreSQL",
                        "MySQL",
                        "SAP HANA",
                        "IBM DB2",
                        "Snowflake",
                        "REST API / File",
                        "Other",
                    ]
                    default_db_idx = db_types.index(src_obj["db_type"]) if src_obj["db_type"] in db_types else 0
                    st.selectbox(
                        "Source Database Type",
                        options=db_types,
                        index=default_db_idx,
                        key=f"da_src_db_type_{selected_src}",
                    )

                    src_desc = st.text_area(
                        "Description (Optional)",
                        value=src_obj["desc"],
                        height=136,
                        max_chars=500,
                        key=f"da_src_desc_{selected_src}",
                    )
                    st.markdown(
                        f'<div class="char-counter">{len(src_desc)}/500</div>',
                        unsafe_allow_html=True,
                    )

        # Card 2: 2. Snowflake Connection Details
        with c2:
            with st.container(key="fcard_da_2", border=True):
                st.markdown(
                    f'<div class="card-header card-header-green">{CARD_ICONS["snowflake"]}'
                    '<div class="card-header-col">'
                    '<span>2. Snowflake Connection Details</span>'
                    '<span class="card-header-sub">Provide Snowflake details for DEV, TEST and PRD environments.</span>'
                    '</div></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_da_2"):
                    _render_env_tabs("top")

                    r_db, r_wh = st.columns(2, gap="small")
                    with r_db:
                        db_val = st.text_input(
                            "Database :red[*]",
                            value=env_defaults["database"],
                            key=f"da_db_{active_env}",
                        )
                    with r_wh:
                        st.text_input(
                            "Warehouse (Optional)",
                            value=env_defaults["warehouse"],
                            key=f"da_wh_{active_env}",
                        )

                    st.text_input(
                        "Role (Optional)",
                        value=env_defaults["role"],
                        key=f"da_role_{active_env}",
                    )

                    conn_method = st.radio(
                        "Connection Method",
                        options=["Existing Connection", "New Connection"],
                        horizontal=True,
                        key=f"da_conn_method_{active_env}",
                    )

                    if conn_method == "Existing Connection":
                        conn_options = [
                            f"Ecolab_Snowflake_{active_env}",
                            f"Ecolab_Enterprise_DW_{active_env}",
                            f"Ecolab_SupplyChain_{active_env}",
                        ]
                        st.selectbox(
                            "Connection Name :red[*]",
                            options=conn_options,
                            index=0,
                            key=f"da_conn_name_{active_env}",
                        )
                    else:
                        st.text_input(
                            "Connection Name :red[*]",
                            placeholder=f"e.g. Custom_Snowflake_{active_env}",
                            key=f"da_new_conn_name_{active_env}",
                        )

        # Card 3: 3. Authentication Details (if New Connection)
        with c3:
            with st.container(key="fcard_da_3", border=True):
                st.markdown(
                    f'<div class="card-header card-header-purple">{CARD_ICONS["lock_purple"]}<span>3. Authentication Details (if New Connection)</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_da_3"):
                    acct_url = st.text_input(
                        "Account URL :red[*]",
                        placeholder="e.g. xy12345.us-east-1.snowflakecomputing.com",
                        key="da_acct_url",
                    )
                    username = st.text_input(
                        "Username :red[*]",
                        placeholder="Enter username",
                        key="da_username",
                    )
                    st.selectbox(
                        "Authentication Method",
                        options=["Password", "Key Pair (RSA)", "SSO / OAuth (Okta)"],
                        index=0,
                        key="da_auth_method",
                    )
                    st.text_input(
                        "Password :red[*]",
                        value="ecolab_secret_token",
                        type="password",
                        key="da_password",
                    )
                    st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
                    with st.container(key="da_test_btn"):
                        if st.button("🔗  Test Connection", use_container_width=True, key="btn_test_conn"):
                            target = acct_url.strip() or env_defaults["conn_name"]
                            st.toast(f"Connected to Snowflake ({active_env}) via {target} in 138 ms!", icon="✅")

        # Card 4: 4. Actions + Note Card
        with c4:
            with st.container(key="fcard_da_4", border=True):
                st.markdown(
                    f'<div class="card-header card-header-amber">{CARD_ICONS["gear_amber"]}<span>4. Actions</span></div>',
                    unsafe_allow_html=True,
                )
                with st.container(key="fbody_da_4"):
                    with st.container(key="da_fetch_btn"):
                        if st.button("🔍  Fetch Schemas & Tables", use_container_width=True, key="btn_fetch_schemas"):
                            st.session_state["sf_results_visible"] = True
                            st.session_state["sf_table_page"] = 1
                            st.session_state["sf_last_refreshed"][active_env] = datetime.now().strftime("%b %d, %Y %I:%M %p")
                            st.toast(f"Fetched schemas & tables for {db_val} ({active_env})!", icon="🔍")

                    with st.container(key="da_clear_btn"):
                        if st.button("🔄  Clear Results", use_container_width=True, key="btn_clear_results"):
                            st.session_state["sf_results_visible"] = False
                            st.toast("Cleared schema & table results preview.", icon="🧹")

            st.markdown(
                f"""
                <div class="note-card" style="min-height: 244px;">
                    <div class="note-card-icon">{CARD_ICONS["info"]}</div>
                    <div>
                        <div class="note-card-title">Note:</div>
                        <div class="note-card-text">
                            <ul>
                                <li>Provide database details for each environment (DEV, TEST, PRD).</li>
                                <li>Click on 'Fetch Schemas & Tables' to retrieve the latest metadata and row counts from Snowflake.</li>
                                <li>Ensure you have the required access/permissions.</li>
                            </ul>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # ===================================================================
        # SECTION 5: 5. Data Availability Details ({active_env})
        # ===================================================================
        with st.container(key="fcard_da_5", border=True):
            refreshed_ts = st.session_state["sf_last_refreshed"].get(active_env, env_defaults["last_refreshed"])
            with st.container(key="da_sec5_header"):
                hdr_left, hdr_right = st.columns([4.8, 3.0], vertical_alignment="center")
                with hdr_left:
                    st.markdown(
                        f'<div style="display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;color:#1e3a8a;">'
                        f'{CARD_ICONS["db_blue"]}<span>5. Data Availability Details ({active_env})</span>'
                        '</div>',
                        unsafe_allow_html=True,
                    )
                with hdr_right:
                    r_ts, r_btn = st.columns([2.3, 0.85], vertical_alignment="center")
                    with r_ts:
                        st.markdown(
                            f'<div style="display:flex;align-items:center;justify-content:flex-end;gap:6px;font-size:11px;color:#334155;">'
                            f'{CARD_ICONS["check_green"]}<span>Last refreshed: {refreshed_ts}</span>'
                            '</div>',
                            unsafe_allow_html=True,
                        )
                    with r_btn:
                        with st.container(key="da_refresh_btn"):
                            if st.button("🔄 Refresh", key="btn_da_refresh", use_container_width=True):
                                st.session_state["sf_results_visible"] = True
                                st.session_state["sf_last_refreshed"][active_env] = datetime.now().strftime("%b %d, %Y %I:%M %p")
                                st.rerun()

            with st.container(key="fbody_da_5"):
                # Sub-tabs inside Section 5
                sub_t_col, _ = st.columns([2.2, 5.5])
                with sub_t_col:
                    _render_env_tabs("sec5")

                st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)

                if not st.session_state["sf_results_visible"]:
                    st.info("Results cleared. Click **Fetch Schemas & Tables** or **Refresh** to retrieve Snowflake metadata.")
                else:
                    schema_col, tables_col = st.columns([0.24, 0.76], gap="medium")

                    # Left Column: Schemas List
                    with schema_col:
                        with st.container(key="da_schema_box"):
                            st.markdown(
                                f'<div style="font-size:12px;font-weight:700;color:#0f172a;margin-bottom:6px;">Schemas ({len(SCHEMAS_CATALOG)})</div>',
                                unsafe_allow_html=True,
                            )
                            schema_q = st.text_input(
                                "Search schemas",
                                placeholder="🔍  Search schemas...",
                                label_visibility="collapsed",
                                key="da_schema_search",
                            )
                            st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

                            visible_schemas = [
                                (name, meta["count"])
                                for name, meta in SCHEMAS_CATALOG.items()
                                if not schema_q or schema_q.lower() in name.lower()
                            ]
                            if not visible_schemas:
                                st.caption("No schemas match search.")
                            else:
                                # Keep compact display (first 7 prominently like screenshot when no filter)
                                display_list = visible_schemas if schema_q else visible_schemas[:7]
                                for s_name, s_cnt in display_list:
                                    is_sel = st.session_state["sf_active_schema"] == s_name
                                    with st.container(key=f"schema_item_{s_name}"):
                                        if st.button(
                                            f"{s_name}   {s_cnt}",
                                            type="primary" if is_sel else "secondary",
                                            use_container_width=True,
                                            key=f"btn_schema_{s_name}",
                                        ):
                                            st.session_state["sf_active_schema"] = s_name
                                            st.session_state["sf_table_page"] = 1
                                            st.rerun()

                    # Right Column: Tables Table & Pagination
                    with tables_col:
                        active_schema = st.session_state["sf_active_schema"]
                        schema_info = SCHEMAS_CATALOG.get(active_schema, SCHEMAS_CATALOG["RAW"])
                        all_tables = schema_info["tables"]

                        t_bar_l, t_bar_r, _ = st.columns([1.95, 2.4, 3.35], vertical_alignment="center")
                        with t_bar_l:
                            st.markdown(
                                f'<div style="font-size:12.5px;font-weight:700;color:#0f172a;">Tables in {active_schema} Schema ({schema_info["count"]})</div>',
                                unsafe_allow_html=True,
                            )
                        with t_bar_r:
                            tbl_q = st.text_input(
                                "Search tables",
                                placeholder="🔍  Search tables...",
                                label_visibility="collapsed",
                                key="da_table_search",
                            )

                        filtered_tables = [
                            t for t in all_tables if not tbl_q or tbl_q.lower() in t[0].lower()
                        ]
                        page_size = 10
                        total_filtered = len(filtered_tables)
                        total_pages = max(1, math.ceil(total_filtered / page_size))
                        cur_page = min(st.session_state["sf_table_page"], total_pages)
                        st.session_state["sf_table_page"] = cur_page

                        start_idx = (cur_page - 1) * page_size
                        page_rows = filtered_tables[start_idx : start_idx + page_size]

                        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
                        with st.container(key="da_theader"):
                            hc1, hc2, hc3, hc4, hc5, hc6 = st.columns([0.45, 2.4, 1.25, 0.95, 1.65, 1.05], vertical_alignment="center")
                            with hc1:
                                st.markdown('<div class="da-th-text">#</div>', unsafe_allow_html=True)
                            with hc2:
                                st.markdown('<div class="da-th-text">Table Name</div>', unsafe_allow_html=True)
                            with hc3:
                                st.markdown('<div class="da-th-text">Row Count</div>', unsafe_allow_html=True)
                            with hc4:
                                st.markdown('<div class="da-th-text">Size (MB)</div>', unsafe_allow_html=True)
                            with hc5:
                                st.markdown('<div class="da-th-text">Last Updated</div>', unsafe_allow_html=True)
                            with hc6:
                                st.markdown('<div class="da-th-text">Actions</div>', unsafe_allow_html=True)

                        if not page_rows:
                            st.info("No matching tables found.")
                        else:
                            for idx_offset, (t_name, t_rows, t_size, t_upd) in enumerate(page_rows):
                                row_num = start_idx + idx_offset + 1
                                with st.container(key=f"da_trow_{active_schema}_{row_num}"):
                                    rc1, rc2, rc3, rc4, rc5, rc6 = st.columns([0.45, 2.4, 1.25, 0.95, 1.65, 1.05], vertical_alignment="center")
                                    with rc1:
                                        st.markdown(f'<div class="da-cell-muted">{row_num}</div>', unsafe_allow_html=True)
                                    with rc2:
                                        st.markdown(f'<div class="da-cell-text"><b>{t_name}</b></div>', unsafe_allow_html=True)
                                    with rc3:
                                        st.markdown(f'<div class="da-cell-muted">{t_rows}</div>', unsafe_allow_html=True)
                                    with rc4:
                                        st.markdown(f'<div class="da-cell-muted">{t_size}</div>', unsafe_allow_html=True)
                                    with rc5:
                                        st.markdown(f'<div class="da-cell-muted">{t_upd}</div>', unsafe_allow_html=True)
                                    with rc6:
                                        with st.container(key=f"preview_row_{active_schema}_{row_num}"):
                                            if st.button("👁 Preview", key=f"btn_prev_{active_env}_{active_schema}_{row_num}"):
                                                _show_table_preview(active_env, db_val, active_schema, t_name, t_rows, t_size)

                        # Pagination footer
                        st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)
                        pg_l, _, pg_r = st.columns([3.0, 2.5, 1.8], vertical_alignment="center")
                        with pg_l:
                            show_from = start_idx + 1 if total_filtered > 0 else 0
                            show_to = min(start_idx + page_size, total_filtered)
                            total_display = schema_info["count"] if not tbl_q else total_filtered
                            st.markdown(
                                f'<div style="font-size:11.2px;color:#475569;">Showing {show_from} to {show_to} of {total_display} tables</div>',
                                unsafe_allow_html=True,
                            )
                        with pg_r:
                            p_cols = st.columns(total_pages + 2, gap="small")
                            with p_cols[0]:
                                with st.container(key="pg_prev"):
                                    if st.button("<", key="pg_btn_prev", disabled=cur_page <= 1, use_container_width=True):
                                        st.session_state["sf_table_page"] = cur_page - 1
                                        st.rerun()
                            for p_num in range(1, total_pages + 1):
                                with p_cols[p_num]:
                                    with st.container(key=f"pg_{p_num}"):
                                        if st.button(
                                            str(p_num),
                                            key=f"pg_btn_{p_num}",
                                            type="primary" if cur_page == p_num else "secondary",
                                            use_container_width=True,
                                        ):
                                            st.session_state["sf_table_page"] = p_num
                                            st.rerun()
                            with p_cols[total_pages + 1]:
                                with st.container(key="pg_next"):
                                    if st.button(">", key="pg_btn_next", disabled=cur_page >= total_pages, use_container_width=True):
                                        st.session_state["sf_table_page"] = cur_page + 1
                                        st.rerun()

        # Bottom Footer Row: View All Environments (left) + Cancel & Save & Update (right)
        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
        env_btn_col, _, cancel_col, save_col = st.columns([1.5, 5.3, 0.85, 1.35], gap="small")

        with env_btn_col:
            with st.container(key="btn_all_envs"):
                if st.button("📋  View All Environments", use_container_width=True, key="btn_view_all_envs"):
                    _show_all_environments(selected_src)

        with cancel_col:
            with st.container(key="btn_cancel"):
                if st.button("Cancel", use_container_width=True, key="cancel_da"):
                    st.toast("Reverted unsaved connection changes.", icon="↩️")

        with save_col:
            with st.container(key="btn_save"):
                if st.button("Save & Update", type="primary", use_container_width=True, key="save_da"):
                    st.success(f"Snowflake availability metadata saved for '{selected_src}' ({active_env}: {db_val})!")
