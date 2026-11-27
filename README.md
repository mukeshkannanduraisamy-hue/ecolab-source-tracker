# Ecolab - Tier 3 Source System Tracker

A multi-page Streamlit web application recreating the **Tier 3 Source System Tracker** platform with pixel-accurate visual parity, authentic Ecolab branding, standardized vertical spacing, and interactive cross-page workflows.

## Pages Included
1. **Add New Source (`Add New Source System`)**: Capture source system metadata, business ownership & SME contacts, vendor info, source database details, planned ingestion cadence, and attachments.
2. **ADO Features (`Add ADO Feature`)**: Create Azure DevOps features linked to Tier 3 Source Systems with related Epics/Stories/Tasks, ownership details, and dependencies.
3. **ServiceNow Tickets (`Create / Link ServiceNow Ticket`)**: Create or link ServiceNow demands/requests tied to source systems and ADO features with security/compliance approvals and priority/impact/urgency triage.
4. **Data Availability (`Snowflake Data Availability`)**: Manage DEV, TEST, and PRD Snowflake connection configs, test connections, fetch & browse schemas (`RAW`, `STG`, `DW`, `INFORMATION_SCHEMA`, etc.), search tables, paginate results, and preview sample rows cleanly.

## Features
- **Exact Ecolab Branding**: Official vector SVG logo with inner oval swirl and cohesive blue/slate corporate theme.
- **Interactive Cross-Page State**: Saving a Source System or ADO Feature dynamically populates selection dropdowns across linked pages.
- **Standardized Spacing**: `10px` vertical margin above fields/rows and `6px` gap between labels and inputs.
- **Interactive Modals**: Tailored *View User Guide* modal per page, Snowflake *Table Data Preview* dialog, and *All Environments* summary dialog.

## Running Locally

```bash
git clone https://github.com/mukeshkannanduraisamy-hue/ecolab-source-tracker.git
cd ecolab-source-tracker
pip install -r requirements.txt
streamlit run app.py
```
