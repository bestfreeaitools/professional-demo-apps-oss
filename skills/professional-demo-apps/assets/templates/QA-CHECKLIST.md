# Demo App QA Checklist

Mark each item PASS, FAIL or NOT VERIFIED and include evidence/notes.

## Repository and code
- [ ] Existing repository inspected before edits
- [ ] No unrelated project files overwritten
- [ ] HTML structure and semantic landmarks checked
- [ ] JavaScript syntax check passed
- [ ] CSS syntax/brace integrity checked
- [ ] Internal links and local assets resolve
- [ ] No secrets or real personal data committed
- [ ] README and demo-only disclaimer present

## Product functionality
- [ ] Every navigation item opens the expected module
- [ ] Search and filters change visible results
- [ ] Forms validate and show useful feedback
- [ ] Create/edit/detail actions work as labelled
- [ ] Simulated workflow transitions update state
- [ ] Charts use coherent values derived from demo data
- [ ] localStorage persistence/reset work where implemented
- [ ] No dead buttons or misleading live-integration claims

## Responsive and accessibility
- [ ] 1440px desktop
- [ ] 1366px desktop
- [ ] 1024px tablet/small laptop
- [ ] 768px tablet
- [ ] 390px mobile
- [ ] 360px mobile
- [ ] No unintended horizontal overflow
- [ ] Mobile navigation and dialogs usable
- [ ] Text, labels, and tap targets readable
- [ ] Keyboard focus visible
- [ ] Reduced-motion preferences respected

## Runtime / live validation
- [ ] Browser console checked (only when browser tooling available)
- [ ] Runtime and failed network requests checked (where available)
- [ ] Vercel production deployment matches intended commit (after user deployment and authorized access)
- [ ] Live desktop visual QA performed (actual browser inspection required)
- [ ] Live mobile visual QA performed (actual browser inspection required)

## Summary
- PASS:
- FAIL:
- NOT VERIFIED:
- Defects fixed:
- Known limitations:
- Commit:
- Deployment URL (only after user deploys):
