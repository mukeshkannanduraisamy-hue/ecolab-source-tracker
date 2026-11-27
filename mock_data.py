import streamlit as st
from datetime import datetime

INITIAL_SOURCE_SYSTEMS = [
    {
        "name": "GT-Nexus",
        "short": "GTN",
        "desc": "Supply chain collaboration platform for suppliers and logistics.",
        "type": "Supply Chain / Logistics",
        "criticality": "Tier 1 - Mission Critical",
        "dept": "Supply Chain",
        "db_type": "Oracle",
        "db_name": "GTNEXUS_PRD",
        "host": "gtnexus.ecolab.com",
        "port": "1521",
    },
    {
        "name": "SAP Ariba",
        "short": "ARIBA",
        "desc": "Cloud procurement, vendor onboarding, and spend management platform.",
        "type": "ERP",
        "criticality": "Tier 1 - Mission Critical",
        "dept": "Finance & Accounting",
        "db_type": "SAP HANA",
        "db_name": "ARIBA_PRD",
        "host": "ariba-db.ecolab.com",
        "port": "30015",
    },
    {
        "name": "Coupa Procurement",
        "short": "COUPA",
        "desc": "Enterprise business spend management and purchase order approvals.",
        "type": "Financial / Accounting",
        "criticality": "Tier 2 - Business Critical",
        "dept": "Finance & Accounting",
        "db_type": "PostgreSQL",
        "db_name": "COUPA_DWH",
        "host": "coupa.ecolab.com",
        "port": "5432",
    },
    {
        "name": "Workday HCM",
        "short": "WDAY",
        "desc": "Global human capital management, organization hierarchy, and payroll feeds.",
        "type": "HR / Payroll",
        "criticality": "Tier 2 - Business Critical",
        "dept": "Human Resources",
        "db_type": "REST API / File",
        "db_name": "WDAY_HCM_PRD",
        "host": "wd5-impl.workday.com",
        "port": "443",
    },
    {
        "name": "Veeva Vault",
        "short": "VEEVA",
        "desc": "Regulatory quality management and product compliance document repository.",
        "type": "SaaS Platform",
        "criticality": "Tier 3 - Operational",
        "dept": "Research, Development & Engineering",
        "db_type": "SQL Server",
        "db_name": "VEEVA_REG_DB",
        "host": "veeva-sql.ecolab.com",
        "port": "1433",
    },
]

INITIAL_ADO_FEATURES = [
    "FEATURE-1234 - GT-Nexus Snowflake Ingestion",
    "FEATURE-2041 - Supplier Master CDC Pipeline",
    "FEATURE-2188 - Ariba Purchase Order Integration",
    "FEATURE-2305 - Tier 3 Data Quality Framework",
]

INITIAL_SERVICENOW_TICKETS = [
    {
        "number": "RITM0012345",
        "type": "Request",
        "source": "GT-Nexus",
        "purpose": "Access Request",
        "status": "In Progress",
    },
    {
        "number": "CHG0045102",
        "type": "Change",
        "source": "SAP Ariba",
        "purpose": "Infrastructure Setup",
        "status": "Approved",
    },
]

SNOWFLAKE_ENV_DEFAULTS = {
    "DEV": {
        "database": "GTNEXUS_DEV",
        "warehouse": "ANALYTICS_WH",
        "role": "DATA_READER",
        "conn_method": "Existing Connection",
        "conn_name": "Ecolab_Snowflake_DEV",
        "last_refreshed": "Jan 20, 2025 10:30 AM",
    },
    "TEST": {
        "database": "GTNEXUS_TEST",
        "warehouse": "ANALYTICS_TEST_WH",
        "role": "DATA_QA_READER",
        "conn_method": "Existing Connection",
        "conn_name": "Ecolab_Snowflake_TEST",
        "last_refreshed": "Jan 20, 2025 09:45 AM",
    },
    "PRD": {
        "database": "GTNEXUS_PRD",
        "warehouse": "PROD_ANALYTICS_WH",
        "role": "PROD_BI_READER",
        "conn_method": "Existing Connection",
        "conn_name": "Ecolab_Snowflake_PRD",
        "last_refreshed": "Jan 20, 2025 08:00 AM",
    },
}

SCHEMAS_CATALOG = {
    "RAW": {
        "count": 18,
        "tables": [
            ("SUPPLIER", "1,245,678", "256.4", "Jan 20, 2025 10:15"),
            ("SUPPLIER_ADDRESS", "567,890", "120.8", "Jan 20, 2025 10:15"),
            ("PURCHASE_ORDER", "2,345,678", "512.6", "Jan 20, 2025 10:14"),
            ("PO_LINE", "5,678,123", "1,024.3", "Jan 20, 2025 10:14"),
            ("SHIPMENT", "987,654", "210.7", "Jan 20, 2025 10:13"),
            ("SHIPMENT_LINE", "2,123,456", "430.2", "Jan 20, 2025 10:13"),
            ("INVOICE", "876,543", "190.1", "Jan 20, 2025 10:12"),
            ("PAYMENT", "234,567", "80.4", "Jan 20, 2025 10:12"),
            ("PRODUCT", "123,456", "45.6", "Jan 20, 2025 10:11"),
            ("LOCATION", "98,765", "32.1", "Jan 20, 2025 10:11"),
            ("CARRIER", "45,320", "18.9", "Jan 20, 2025 10:10"),
            ("CONTAINER", "654,120", "142.3", "Jan 20, 2025 10:10"),
            ("CUSTOMS_ENTRY", "312,840", "95.2", "Jan 20, 2025 10:09"),
            ("PACKING_LIST", "1,430,210", "310.5", "Jan 20, 2025 10:09"),
            ("ORDER_STATUS", "4,120,005", "612.8", "Jan 20, 2025 10:08"),
            ("CURRENCY_RATE", "18,450", "4.2", "Jan 20, 2025 10:08"),
            ("SUPPLIER_CONTACT", "340,120", "64.7", "Jan 20, 2025 10:07"),
            ("AUDIT_LOG", "8,920,310", "1,420.0", "Jan 20, 2025 10:05"),
        ],
    },
    "STG": {
        "count": 25,
        "tables": [
            ("STG_SUPPLIER_CLEAN", "1,245,100", "248.1", "Jan 20, 2025 10:20"),
            ("STG_PURCHASE_ORDER", "2,340,980", "498.0", "Jan 20, 2025 10:19"),
            ("STG_PO_LINE_ENRICHED", "5,670,000", "980.4", "Jan 20, 2025 10:18"),
            ("STG_SHIPMENT_TRACKING", "985,400", "205.2", "Jan 20, 2025 10:18"),
            ("STG_INVOICE_MATCH", "874,120", "182.9", "Jan 20, 2025 10:17"),
            ("STG_PAYMENT_RECON", "234,500", "78.1", "Jan 20, 2025 10:16"),
            ("STG_PRODUCT_MASTER", "123,450", "44.0", "Jan 20, 2025 10:15"),
            ("STG_LOCATION_GEO", "98,760", "31.5", "Jan 20, 2025 10:15"),
            ("STG_CARRIER_KPI", "45,300", "17.8", "Jan 20, 2025 10:14"),
            ("STG_CUSTOMS_CLEARANCE", "312,500", "91.4", "Jan 20, 2025 10:12"),
            ("STG_VENDOR_SCORECARD", "142,800", "38.2", "Jan 20, 2025 10:11"),
            ("STG_LEAD_TIME_CALC", "890,210", "156.7", "Jan 20, 2025 10:10"),
        ],
    },
    "DW": {
        "count": 42,
        "tables": [
            ("DIM_SUPPLIER", "1,245,100", "230.5", "Jan 20, 2025 10:25"),
            ("DIM_PRODUCT", "123,450", "41.2", "Jan 20, 2025 10:25"),
            ("DIM_LOCATION", "98,760", "29.8", "Jan 20, 2025 10:24"),
            ("DIM_DATE", "7,305", "1.4", "Jan 20, 2025 10:24"),
            ("FACT_PURCHASE_ORDERS", "5,670,000", "1,120.6", "Jan 20, 2025 10:23"),
            ("FACT_SHIPMENTS", "2,120,000", "410.4", "Jan 20, 2025 10:22"),
            ("FACT_INVOICES", "874,120", "175.3", "Jan 20, 2025 10:21"),
            ("FACT_PAYMENTS", "234,500", "72.0", "Jan 20, 2025 10:20"),
            ("AGG_SUPPLIER_SPEND_MONTHLY", "412,300", "85.6", "Jan 20, 2025 10:19"),
            ("AGG_ON_TIME_DELIVERY", "195,400", "42.3", "Jan 20, 2025 10:18"),
            ("MART_SUPPLY_CHAIN_KPI", "68,900", "19.7", "Jan 20, 2025 10:17"),
        ],
    },
    "INFORMATION_SCHEMA": {
        "count": 8,
        "tables": [
            ("TABLES", "118", "0.8", "Jan 20, 2025 10:30"),
            ("COLUMNS", "1,842", "3.4", "Jan 20, 2025 10:30"),
            ("VIEWS", "34", "0.4", "Jan 20, 2025 10:30"),
            ("TABLE_CONSTRAINTS", "96", "0.3", "Jan 20, 2025 10:30"),
            ("LOAD_HISTORY", "4,512", "6.2", "Jan 20, 2025 10:29"),
            ("COPY_HISTORY", "3,210", "4.9", "Jan 20, 2025 10:28"),
            ("WAREHOUSE_METERING", "1,024", "1.8", "Jan 20, 2025 10:27"),
            ("QUERY_HISTORY", "12,840", "18.5", "Jan 20, 2025 10:26"),
        ],
    },
    "ECOLAB_DQ": {
        "count": 15,
        "tables": [
            ("DQ_RULE_DEFINITIONS", "245", "1.2", "Jan 20, 2025 10:28"),
            ("DQ_EXECUTION_LOG", "84,320", "32.6", "Jan 20, 2025 10:28"),
            ("DQ_ANOMALY_ALERTS", "1,420", "4.1", "Jan 20, 2025 10:27"),
            ("DQ_NULL_CHECK_SUMMARY", "18,900", "8.4", "Jan 20, 2025 10:26"),
            ("DQ_REFERENTIAL_INTEGRITY", "9,450", "5.2", "Jan 20, 2025 10:25"),
            ("DQ_FRESHNESS_SLA", "3,120", "2.1", "Jan 20, 2025 10:24"),
        ],
    },
    "UTIL": {
        "count": 6,
        "tables": [
            ("ETL_WATERMARK", "118", "0.2", "Jan 20, 2025 10:29"),
            ("BATCH_JOB_RUNS", "42,100", "14.8", "Jan 20, 2025 10:29"),
            ("PIPELINE_CONFIG", "86", "0.1", "Jan 20, 2025 10:25"),
            ("ERROR_QUARANTINE", "2,410", "5.9", "Jan 20, 2025 10:22"),
            ("EMAIL_NOTIFICATIONS", "11,230", "3.7", "Jan 20, 2025 10:20"),
            ("SNOWPIPE_STATUS", "18", "0.1", "Jan 20, 2025 10:18"),
        ],
    },
    "OTHER": {
        "count": 4,
        "tables": [
            ("ARCHIVE_LEGACY_PO", "4,120,000", "890.4", "Jan 18, 2025 04:00"),
            ("SANDBOX_MAPPING_REF", "1,250", "0.9", "Jan 19, 2025 14:22"),
            ("TEMP_BACKFILL_JAN", "540,210", "112.5", "Jan 20, 2025 02:10"),
            ("VALIDATION_SNAPSHOT", "95,000", "21.0", "Jan 20, 2025 06:00"),
        ],
    },
    "FINANCE_MART": {
        "count": 11,
        "tables": [
            ("FIN_ACCRUALS", "432,100", "92.3", "Jan 20, 2025 09:40"),
            ("FIN_COST_CENTER_MAP", "12,400", "4.5", "Jan 20, 2025 09:35"),
        ],
    },
    "SUPPLY_MART": {
        "count": 14,
        "tables": [
            ("SUP_FREIGHT_COSTS", "782,300", "164.0", "Jan 20, 2025 09:55"),
            ("SUP_PORT_CONGESTION", "94,100", "22.1", "Jan 20, 2025 09:50"),
        ],
    },
    "GOVERNANCE": {
        "count": 7,
        "tables": [
            ("PII_TAG_INVENTORY", "610", "0.5", "Jan 20, 2025 09:10"),
            ("ACCESS_AUDIT_TRAIL", "128,900", "41.8", "Jan 20, 2025 09:05"),
        ],
    },
    "LANDING": {
        "count": 9,
        "tables": [
            ("LND_GTNEXUS_JSON", "1,850,400", "640.2", "Jan 20, 2025 10:02"),
            ("LND_EDI_850", "920,110", "215.4", "Jan 20, 2025 10:01"),
        ],
    },
    "SNAP_ARCHIVE": {
        "count": 5,
        "tables": [
            ("SNAP_2024_Q4", "6,400,200", "1,380.0", "Jan 02, 2025 00:05"),
        ],
    },
}


def init_session_state():
    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "Add New Source"
    if "source_systems" not in st.session_state:
        st.session_state["source_systems"] = list(INITIAL_SOURCE_SYSTEMS)
    if "ado_features" not in st.session_state:
        st.session_state["ado_features"] = list(INITIAL_ADO_FEATURES)
    if "servicenow_tickets" not in st.session_state:
        st.session_state["servicenow_tickets"] = list(INITIAL_SERVICENOW_TICKETS)
    if "sf_active_env" not in st.session_state:
        st.session_state["sf_active_env"] = "DEV"
    if "sf_active_schema" not in st.session_state:
        st.session_state["sf_active_schema"] = "RAW"
    if "sf_table_page" not in st.session_state:
        st.session_state["sf_table_page"] = 1
    if "sf_results_visible" not in st.session_state:
        st.session_state["sf_results_visible"] = True
    if "sf_last_refreshed" not in st.session_state:
        st.session_state["sf_last_refreshed"] = {
            k: v["last_refreshed"] for k, v in SNOWFLAKE_ENV_DEFAULTS.items()
        }


def get_sample_rows_for_table(schema_name: str, table_name: str, env: str):
    """Generate realistic sample columns & rows for the Snowflake Preview dialog."""
    upper = table_name.upper()
    if "SUPPLIER" in upper:
        return [
            {"SUPPLIER_ID": "SUP-10421", "SUPPLIER_NAME": "ChemLogix Global Inc.", "COUNTRY": "US", "TIER_STATUS": "Approved", "ENV": env, "UPDATED_AT": "2025-01-20 10:15:02"},
            {"SUPPLIER_ID": "SUP-10422", "SUPPLIER_NAME": "Nordic Freight Logistics", "COUNTRY": "DE", "TIER_STATUS": "Approved", "ENV": env, "UPDATED_AT": "2025-01-20 10:14:48"},
            {"SUPPLIER_ID": "SUP-10423", "SUPPLIER_NAME": "Pacific Packaging Co.", "COUNTRY": "SG", "TIER_STATUS": "Pending Review", "ENV": env, "UPDATED_AT": "2025-01-20 10:12:19"},
            {"SUPPLIER_ID": "SUP-10424", "SUPPLIER_NAME": "Allied Polymers Ltd.", "COUNTRY": "UK", "TIER_STATUS": "Approved", "ENV": env, "UPDATED_AT": "2025-01-20 10:10:05"},
            {"SUPPLIER_ID": "SUP-10425", "SUPPLIER_NAME": "Midwest Containers LLC", "COUNTRY": "US", "TIER_STATUS": "Approved", "ENV": env, "UPDATED_AT": "2025-01-20 10:08:51"},
        ]
    if "PO" in upper or "PURCHASE" in upper or "ORDER" in upper:
        return [
            {"PO_NUMBER": "PO-992041", "VENDOR_CODE": "V-4012", "CURRENCY": "USD", "TOTAL_AMOUNT": 48250.00, "ENV": env, "STATUS": "OPEN"},
            {"PO_NUMBER": "PO-992042", "VENDOR_CODE": "V-4088", "CURRENCY": "EUR", "TOTAL_AMOUNT": 19400.50, "ENV": env, "STATUS": "APPROVED"},
            {"PO_NUMBER": "PO-992043", "VENDOR_CODE": "V-4105", "CURRENCY": "USD", "TOTAL_AMOUNT": 124500.00, "ENV": env, "STATUS": "IN_TRANSIT"},
            {"PO_NUMBER": "PO-992044", "VENDOR_CODE": "V-4221", "CURRENCY": "GBP", "TOTAL_AMOUNT": 8720.25, "ENV": env, "STATUS": "RECEIVED"},
            {"PO_NUMBER": "PO-992045", "VENDOR_CODE": "V-4012", "CURRENCY": "USD", "TOTAL_AMOUNT": 31800.00, "ENV": env, "STATUS": "OPEN"},
        ]
    if "SHIPMENT" in upper or "CARRIER" in upper or "CONTAINER" in upper:
        return [
            {"SHIPMENT_ID": "SHP-77812", "MODE": "OCEAN", "ORIGIN_PORT": "USHOU", "DEST_PORT": "NLRTM", "ENV": env, "ETA": "2025-02-04"},
            {"SHIPMENT_ID": "SHP-77813", "MODE": "TRUCK", "ORIGIN_PORT": "USCHI", "DEST_PORT": "USMSP", "ENV": env, "ETA": "2025-01-22"},
            {"SHIPMENT_ID": "SHP-77814", "MODE": "AIR", "ORIGIN_PORT": "SGSIN", "DEST_PORT": "DEHAM", "ENV": env, "ETA": "2025-01-24"},
            {"SHIPMENT_ID": "SHP-77815", "MODE": "OCEAN", "ORIGIN_PORT": "CNSHA", "DEST_PORT": "USLAX", "ENV": env, "ETA": "2025-02-11"},
            {"SHIPMENT_ID": "SHP-77816", "MODE": "RAIL", "ORIGIN_PORT": "CAPRR", "DEST_PORT": "USCHI", "ENV": env, "ETA": "2025-01-27"},
        ]
    if "INVOICE" in upper or "PAYMENT" in upper:
        return [
            {"DOC_ID": "INV-50112", "PO_REF": "PO-992041", "AMOUNT_USD": 48250.00, "PAYMENT_TERMS": "NET45", "ENV": env, "MATCHED": True},
            {"DOC_ID": "INV-50113", "PO_REF": "PO-992042", "AMOUNT_USD": 21105.75, "PAYMENT_TERMS": "NET30", "ENV": env, "MATCHED": True},
            {"DOC_ID": "INV-50114", "PO_REF": "PO-992044", "AMOUNT_USD": 11090.00, "PAYMENT_TERMS": "NET60", "ENV": env, "MATCHED": False},
            {"DOC_ID": "INV-50115", "PO_REF": "PO-992045", "AMOUNT_USD": 31800.00, "PAYMENT_TERMS": "NET45", "ENV": env, "MATCHED": True},
        ]
    return [
        {"RECORD_KEY": f"{upper[:4]}-001", "SCHEMA_NAME": schema_name, "TABLE_NAME": table_name, "ENV": env, "IS_ACTIVE": True, "INGESTION_TS": "2025-01-20 10:15:00"},
        {"RECORD_KEY": f"{upper[:4]}-002", "SCHEMA_NAME": schema_name, "TABLE_NAME": table_name, "ENV": env, "IS_ACTIVE": True, "INGESTION_TS": "2025-01-20 10:14:22"},
        {"RECORD_KEY": f"{upper[:4]}-003", "SCHEMA_NAME": schema_name, "TABLE_NAME": table_name, "ENV": env, "IS_ACTIVE": True, "INGESTION_TS": "2025-01-20 10:11:09"},
        {"RECORD_KEY": f"{upper[:4]}-004", "SCHEMA_NAME": schema_name, "TABLE_NAME": table_name, "ENV": env, "IS_ACTIVE": False, "INGESTION_TS": "2025-01-20 10:08:44"},
    ]
