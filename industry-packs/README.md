# Industry briefs
All five files are fictional exercises for a preselected niche. They carry typed records, assumptions, acceptance criteria, transitions, mobile guidance, QA placeholders and suggested labels. Duplicate one outside the toolkit to begin a project. Run the workflow reviewer on your copy. Replace fixture assumptions with verified evidence before making business claims.

| Pack | Exercise | Check |
|---|---|---|
| restaurant | Manage tables and party size | A six-person party cannot take a two-seat table |
| property-maintenance | Assign a repair by priority | One technician cannot take two visits in one hour |
| garage-management | Move jobs through service bays | A bay conflict preserves the first booking |
| salon | Track a stylist's appointments | Reject a second booking with the same stylist and time |
| retail | Reserve inventory for pickup | Check available stock before reserving, then restore it on cancellation |

Salon and retail are planning exercises only. For retail supply a stock ledger and add a cancellation path when implementing. The workflow reviewer checks structure and state consistency. Domain rules require separate app tests.

The three HTML pages embed their respective JSON fixtures for offline use. Editing a JSON file does not change the page automatically. Keep its embedded pack in sync and run tests/packs.py. Never paste untrusted text into HTML. Use escaped JSON with literal less-than characters encoded as Unicode escapes.
