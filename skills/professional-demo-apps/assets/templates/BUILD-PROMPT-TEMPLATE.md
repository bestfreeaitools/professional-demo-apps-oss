# Professional Niche Demo Build Prompt

Use this only AFTER:
1. The user has selected a niche.
2. Deep research has been completed and presented.
3. The user authorized a local build in a specified workspace. Commit, push and deployment each require separate explicit scope.

## Role
Act as a senior SaaS product architect, industry operations researcher, product designer, UI/UX specialist, frontend engineer and QA engineer.

## Project context
- Selected niche:
- Target geography:
- Business type / buyer:
- Demo product name:
- Primary users:
- Optional destination repository:
- Branch:
- Required locale / currency / date format:
- Reference examples (inspiration only):
- User-provided constraints:

## Mandatory preparation
- Inspect the authorized workspace and any relevant branch before changes. Confirm it is empty or preserve useful starter content.
- Read niche research, architecture plan, design-system brief, and master skill.
- Use the built-in design checklist. External tools require separate permission.
- Plan entities, sample records, workflow transitions, KPIs and validation before coding.
- Do not ask questions already answered by the research/user. Ask only for a genuinely blocking missing detail.

## Product quality
Create a bespoke industry-specific static demo, not a recoloured generic template.
- HTML5, CSS3, vanilla JavaScript by default.
- Professional responsive application with coherent brand and visual hierarchy.
- Industry-specific navigation, records, statuses, filters, forms, charts, KPIs and language.
- Realistic but fictional, internally consistent seed data.
- Functional search, filters, sorting where appropriate, forms, details, modals/drawers, toasts and workflow transitions.
- All visible controls work meaningfully.
- LocalStorage only for demo persistence; make reset possible.
- Label simulated integrations and demo-only records clearly.
- No production backend, database, auth, payments, real customer data, secrets or live integrations in this prototype.
- Use accessible semantic markup, readable typography, visible focus, keyboard support, adequate tap targets, and reduced-motion handling.
- Charts must answer operational questions and derive from seeded data.
- Mobile layout must preserve the important tasks.

## Required code structure
Choose a maintainable project structure appropriate to the size. Prefer:
- index.html
- assets/css/styles.css
- assets/js/app.js (split into modules if complexity warrants)
- assets/images/ and assets/icons/ when needed
- README.md
- RESEARCH.md or concise source notes when appropriate
- QA-CHECKLIST.md
- vercel.json only if necessary for static deployment

## QA before push
Run the available static and functional checks. Validate JavaScript syntax, HTML/CSS integrity, asset paths, module navigation, search/filter, form validation, state transitions, chart values, persistence, responsive breakpoints and accessibility affordances. Use real browser QA only when browser tools are actually available. Mark every test PASS / FAIL / NOT VERIFIED.

## Local handoff
Report changed paths, preview steps, test evidence and limitations. Stop here unless explicitly authorized for the next operation.
For an authorized commit review the diff, selected files and target. For an authorized push verify the exact repository and branch and report the resulting SHA. Never infer deployment permission. Apply the same rules to each revision.
