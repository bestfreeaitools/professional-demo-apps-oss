# Professional Demo Apps v0.6.0

First official open-source release, prepared for maintainer approval. Professional Demo Apps is an MIT-licensed, self-contained workflow skill and static prototype toolkit for small-business software.

## Highlights

- A twelve-stage, approval-gated workflow from niche selection and research through planning, prototype QA and handoff.
- Ten reusable documents for research, requirements, architecture, design, build prompts, synthetic data, QA and iteration.
- Three interactive offline examples: restaurant dinner service, property maintenance dispatch and garage workshop bookings. Explore them through START.html, with fictional data and no API key or account.
- Five structured industry briefs, including salon and retail planning exercises.
- A standard-library Python reviewer for consistent briefs and fixtures; local validation and project-scoped installation workflows.
- Documentation, six desktop/mobile screenshots, contribution guidance, governance, support and security reporting.

## Security and reliability

The audited rc.4 baseline replaces a case-sensitive HTML script-tag regular expression with standard-library HTMLParser and strict single-script/CSP digest checks. Twenty regression cases cover fail-closed behavior. The checker is not a general HTML sanitizer. GitHub CodeQL alert #1 was fixed via pull request #1; the baseline subsequently passed all six toolkit jobs and both CodeQL analyses on main.

The stable version revises release metadata and documentation only. The examples, reviewer, executable test logic, dependency locks, SHA-pinned workflow actions and MIT license remain unchanged. The stable revision must pass hosted validation before publication. See [test report](TEST-REPORT.md).

## Installation

Download and extract the approved archive into a new directory. Verify its separately supplied SHA-256, then follow [installation instructions](INSTALL.md) and [quickstart](docs/quickstart.md). The static demos need only a browser; the optional reviewer needs Python 3.10 or newer. Copy the complete skill folder into a disposable project if using an agent.

## Compatibility and limitations

Local installer layouts for Codex, Claude Code and Cursor have been exercised; local Codex skill discovery has been checked. Live model behavior, Claude Code and Cursor host discovery, comparative agent quality, physical devices and non-Chromium browser coverage remain unverified. These prototypes are not production systems: no authentication, shared backend, real payments or live integrations. Use fictional records only.

## Contribute

See [contribution guidance](CONTRIBUTING.md), [security policy](SECURITY.md), [roadmap](ROADMAP.md) and [MIT license](LICENSE). Report vulnerabilities privately, never in public issues containing sensitive information.
