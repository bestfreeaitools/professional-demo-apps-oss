# Project governance

Proposed operating policy for the first public release. The initial repository owner, **bestfreeaitools**, is the release steward. No external maintainers or guaranteed support hours are assumed.

## Responsibility and decisions

- Contributors may propose changes, prepare examples, reproduce bugs and review pull requests.
- Maintainers triage reports, protect private disclosures, review permissions and provenance, and record acceptance criteria. A merged patch does not grant someone release access.
- The steward grants or revokes write access, resolves unresolved design decisions and approves releases. Record changes to maintainer roles in this document. Offer roles privately and obtain consent before listing an individual.

For routine fixes, use a focused pull request and passing applicable checks. For breaking changes to the brief schema, data handling, agent permissions or licensing, open a design discussion first. Document alternatives, impact on existing users, migration and the final rationale. Verify rights before any licensing change. Request independent review for sensitive changes. Record an unavailable review or unresolved objection explicitly and defer a risky release until resolved.

Anyone may request reconsideration with new evidence. A maintainer with a material conflict should disclose it and step aside for an uninvolved reviewer. If no independent reviewer is available, defer disputed decisions. Redact sensitive details from public records.

## Releases and incidents

Keep release candidates identifiable with an rc suffix. The steward checks the [release checklist](docs/release-checklist.md), tests and archive digest before authorizing publication. If a serious defect is reported, pause distribution, evaluate affected versions privately, prepare a corrected version and explain the migration without exposing confidential details.
