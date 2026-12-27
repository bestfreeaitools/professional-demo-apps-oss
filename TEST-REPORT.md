# Phase 11A · v0.6.0

Stable release preparation uses the verified rc.4 content. The previously merged baseline passed all six GitHub Actions toolkit jobs and both CodeQL analyses on main. GitHub confirmed zero open CodeQL alerts on main and alert #1 fixed through pull request #1; Dependabot and secret scanning showed no unresolved alerts at the Phase 10E check. See the [hosted toolkit run](https://github.com/bestfreeaitools/professional-demo-apps-oss/actions/runs/51997173585), [CodeQL run](https://github.com/bestfreeaitools/professional-demo-apps-oss/actions/runs/51997172920) and [remediation PR](https://github.com/bestfreeaitools/professional-demo-apps-oss/pull/1). These are baseline results; the new stable version has not been uploaded or hosted-tested.

The stable package is subject to local retesting and the separate release manifest. No runtime, example, test code, action pin, dependency or license changes are included. Live model behavior is not verified. Publication requires separate approval.

# Phase 10C · v0.6.0-rc.4

CodeQL alert #1 (py/bad-tag-filter) concerned case-sensitive HTML script extraction in a test helper. The regex is removed; the parser requires a single plain inline script and exact CSP script-src digest. The exception remains scoped to the reviewed paths, line, digest and scanner finding type. The regression suite runs in the existing secrets job. See [Compatibility](COMPATIBILITY.md) for hosted and local scope. At that phase the candidate was local only; subsequent hosted verification on main confirmed the alert was fixed via pull request #1. Local retest: Python 3.10.22, 3.12.16 and 3.13.5 each passed 24 integration tests, 11 reliability tests and 20 new regression tests (165 executions of 55 unique tests), inventory, five packs and documentation checks. Three browser and security suites passed using Playwright 1.66.1 with standalone Chromium 158.0.8127.0, not the hosted managed browser. Three installer layouts and local Codex discovery passed; no model calls. actionlint 1.7.12 passed. The hash-locked scanner found only three reviewed CSP digests; the synthetic scope probe still detects source markers. Fresh PyPI, npm and OSV queries found no matching listed vulnerabilities for the locked dependencies; all nine wheel hashes matched registry metadata. No security scan guarantees absence of vulnerabilities.

Historical test records follow.

# Phase 9G · v0.6.0-rc.3

The prior rc.2 private hosted run passed all six jobs. This revision migrates three official GitHub actions to full Node 24-compatible commit pins and disables automatic npm caching. It also checks launcher version consistency. See [Compatibility](COMPATIBILITY.md) for scope. At the time of that local review hosted rc.3 was pending; the subsequent hosted run passed all six toolkit jobs without warnings. Local history and dependency review evidence is kept outside the public-export tree.

- Core and reliability: 35 unique tests on Python 3.10.22, 3.12.16 and 3.13.5 (105 executions), all passed; inventory, five packs, 86 local Markdown references and six screenshots also passed on each runtime.
- Three portability installations passed on Node 24.24.0 and Skills CLI 1.12.2; local Codex metadata discovery passed. No live model inference.
- Browser and security suites passed for all three apps using the hash-locked Playwright 1.66.1 and standalone Chromium 158.0.8127.0. The Playwright-managed browser download was unavailable in the local environment, so this is not evidence of the exact CI browser environment.
- actionlint 1.7.12 passed. The hash-locked secret scanner detected the synthetic source probes and only the three reviewed public CSP digests in the candidate.
- All nine Python and four npm package versions checked against package advisories and OSV: no listed vulnerabilities matched at the time of review. This is not a security guarantee.

# Phase 9D · v0.6.0-rc.2

The rc.1 private hosted workflow passed the three Python jobs, browser job and installer portability job. The secret-report step rejected a finding in generated checkout metadata. This is not evidence of a confirmed credential. The exact hosted match was not recovered.

This local revision excludes only root Git metadata, proves detection is still active for three synthetic source probes, and runs the same scanner and restrictive report validator. The new scope is tested in a disposable Git checkout. The subsequent private hosted rc.2 run passed all six jobs.

# Phase 8 · v0.6.0-rc.1

Final local review adds browser security regression checks across all three example apps, locked CI dependencies and an explicit check of the secret scanner report. Dependency advisories are a point-in-time check, not a guarantee. See [security policy](SECURITY.md). At the time of that local review, hosted CI and live model execution were not verified.

# Phase 7 · v0.5.0-rc.1

An additional regression test ensures that two transitions sharing a screen produce one screen name in the build brief. The review checks cover relative Markdown paths, screenshot dimensions, issue template headers and version consistency. Run `python3 -I tests/docs.py` from the root. The gallery captures use fresh browser contexts with fictional data. Local tests do not establish that GitHub has rendered or accepted these templates.

For Phase 6 results see [Compatibility](COMPATIBILITY.md). Earlier test records follow.

# Phase 5 | Example apps and industry briefs
Three local HTML applications were exercised via the launcher in headless Chromium. All opened with eight fictional records. Juniper showed 24 covers, Fieldwork two unresolved urgent repairs and Apex £1,240 in sample quotes. Each app passed tests for search, status and resource filters, conflict rejection, creation, editing, reload, both forward transitions, removal and reset. Juniper also rejected oversized parties. No page errors were reported during the scripted run.

Document width, ticket overflow and form fit were checked at 1440, 1366, 1024, 768, 390 and 360 CSS pixels. Interaction tests ran at 360. These are simulated viewport checks in one browser. Physical devices, other browsers, screen readers and hosted deployments remain unverified. No live calls, production storage, login or payments are implemented.

All five briefs passed the Phase 4 reviewer and the three embedded app fixtures matched their JSON packs. The blank QA declarations remain unverified by design for each new project. Browser tests use external development tools. No browser binaries or external libraries ship with the sample apps.

# Local integration report | 0.2.0-rc.1
26 December 2026 · Review build

24 tests passed locally. Run the verbose command in README for individual results. Seven tests cover a complete synthetic run, all twelve early-stop positions, reported pass and failure handling, untrusted inputs, isolated copying with file comparison, and malformed CLI input. Seventeen rejection tests cover invalid data declarations, shortlist dimensions and ratings, duplicates, unknown choices, evidence categories, missing sources, incomplete requirements, state transitions, responsive design, records, QA coverage, evidence and feedback.

The garage case is an input fixture. Its QA is deliberately NOT VERIFIED. The helper checks structured fields and consistency. It cannot authenticate sources, detect every personal detail, confirm that a person approved an operation or prove a model will follow instructions. It has no remote action implementation. The local tests exercise Python and package structure. Live Codex, Claude Code, Cursor, browser application tests and hosted GitHub Actions remain unverified. See tests/scenarios.md for host checks.

The original MIT attribution is retained. No external skill is bundled. The review ZIP excludes Git history and populated customer records. The sample is fictional. Publication requires separate authorization.
