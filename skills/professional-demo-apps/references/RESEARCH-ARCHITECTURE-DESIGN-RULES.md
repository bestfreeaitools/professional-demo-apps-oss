# Research, Architecture and Design Rules

## Evidence-driven discovery
- Use current sources for business counts, market changes, pricing, competitor capabilities and regulatory claims.
- Prefer official statistics, regulators, trade bodies, competitor product/pricing documentation and credible business publications.
- Record source title, publisher, URL and date accessed.
- Separate verified facts, vendor claims, estimates, assumptions and assistant analysis.
- No invented TAM/SAM/SOM, market share, ROI, adoption or willingness-to-pay claims.

## Workflow architecture
For each major workflow document:
1. Trigger and user goal.
2. Actor and their role.
3. Required inputs.
4. Validation and business rules.
5. State machine / transitions.
6. Success and failure feedback.
7. Exceptions / escalation.
8. Related records and history.
9. KPI impact.
10. Demo simulation versus production implementation.

## Data integrity
- Define entities and relationships before seeding records.
- Ensure totals, statuses, dates, assigned staff, linked properties/jobs and financial values agree.
- Use a fixed reproducible seed dataset.
- Make clear which records are fictional.
- Avoid presenting sample figures as real industry benchmarks.
- Derive KPI values and charts from the same sample data wherever practical.

## Security and production boundary
Even though the demo is static:
- Do not embed API keys, tokens or secrets.
- Do not request real passwords, payment details or sensitive personal/health data.
- Do not expose actual customer data in public demo code.
- Explain that client-specific authentication, permission enforcement, audit trails, encryption, backups, server validation and integrations require production design.
- Use role labels as illustrative UI only; static front-end roles are not security boundaries.

## Maintainability
- Keep data, rendering, state transitions and event handling logically separated.
- Avoid one giant inline script when the application is multi-module.
- Use stable IDs and semantic attributes.
- Centralize formatting, statuses, design tokens and navigation config.
- Add concise comments around non-obvious business logic.
- Avoid unnecessary dependencies and build tooling.
- Provide deterministic reset/seed behaviour.

## Design quality and originality
- Base modules on actual user jobs-to-be-done, not a competitor feature checklist.
- One coherent brand per app, with meaningful visual differentiation between module types.
- Choose chart type based on data and question, never decoration.
- Keep all primary user paths obvious and efficient.
- Empty, loading, error, confirmation, success and disabled states are part of the design.
- Tables must have sensible density, clear hierarchy and useful responsive treatment.
- Mobile layouts should prioritize mobile tasks and avoid simply shrinking desktop tables.
- Use meaningful labels and status text; color is supplementary.
- Do not use fake metrics, random chart values, dead buttons or misleading external integration toggles.

## Release discipline
- Every push is a code handoff, not a deployment approval.
- Record commit SHA and QA coverage.
- User manually deploys to Vercel and performs visual acceptance.
- Live QA requires actual access to the production URL and browser/device inspection.
- If visual QA cannot be done, mark NOT VERIFIED.
- No unrequested change after the handoff; wait for user review.
