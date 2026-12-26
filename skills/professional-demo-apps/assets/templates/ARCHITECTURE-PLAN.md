# Demo Application Architecture Plan

Complete after deep niche research and before implementation.

## 1. Product framing
- Product name:
- Specific industry segment:
- Geography / locale:
- Primary buyer:
- Primary daily user:
- Top user jobs-to-be-done:
- Demo promise:

## 2. Roles and permissions (conceptual demo)
| Role | Needs | Key screens/actions | Production permission notes |
|---|---|---|---|

## 3. Information architecture
| Navigation group | Module | Primary purpose | Mobile priority |
|---|---|---|---|

## 4. Domain entities and relationships
| Entity | Key fields | Relationships | Sample record count |
|---|---|---|---|

Describe relationships and lifecycle states. Keep demo data local and synthetic.

## 5. Workflow specifications
For each workflow:
- Entry trigger:
- Preconditions:
- User actions:
- State transitions:
- Validation:
- Success feedback:
- Failure/edge cases:
- Audit/history shown in demo:
- Production-only dependencies:

## 6. KPI definitions
| KPI | Formula/definition | Source entities | Date window | Caveats |
|---|---|---|---|---|

KPIs must be mathematically consistent with the seeded sample data.

## 7. Screen specifications
For each screen:
- User goal:
- Header/actions:
- Filters:
- Table/card/list structure:
- Detail view:
- Create/edit forms:
- Empty/loading/error states:
- Responsive behaviour:
- Accessibility notes:

## 8. Demo technical architecture
- Static HTML entry:
- CSS tokens / stylesheets:
- JS modules / data stores:
- Chart rendering:
- Local persistence:
- Static assets:
- Routing strategy (hash/history/no-router):
- Vercel static hosting notes:

## 9. Production boundary
Explicitly list features simulated in-browser and production services required later (authentication, database, server validation, notifications, payments, file storage, integrations, permissions, backups, observability, etc.).

## 10. Risks / assumptions / prospect questions
Separate evidence-backed requirements from design decisions and assumptions.
