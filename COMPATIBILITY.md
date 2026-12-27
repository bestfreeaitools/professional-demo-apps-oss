# Compatibility and verification · v0.6.0

## What ran
Linux, temporary projects, Skills CLI 1.12.2 in copy mode, Node 24.24.0. The installer used a local path. Each target received the same 17 files byte for byte, including the MIT license. Each installed Python helper produced identical output on the fictional garage input. This verifies file layout and helper execution. No model inference was invoked.

| Target | Project folder used by installer | Discovery in host | Model behavior |
|---|---|---|---|
| Codex | .agents/skills/professional-demo-apps | Enabled, local app-server skills/list on 0.172.0-alpha.2 | Unverified |
| Claude Code | .claude/skills/professional-demo-apps | Host unavailable | Unverified |
| Cursor | .agents/skills/professional-demo-apps | Host unavailable | Unverified |

The target folder is an observation for this installer version. For manual installation copy the whole skill directory to a disposable project and restart the target client. Keep existing installations separate. See tests/scenarios.md for the eight remaining behavioral checks. Record version, tool calls and evidence in an independent test project. Restrict network and remote writes during testing.

## Reproduce from the extracted root
Use Python 3.10, 3.12 or 3.13. No packages are needed for the first four commands.

    python3 -I validate.py
    python3 -I tests/integration.py -v
    python3 -I tests/reliability.py -v
    python3 -I tests/packs.py

Optional checks require separately installed tools. Use the paths appropriate to your machine.

    PDA_SKILLS_CLI=/path/to/skills python3 -I tests/portability.py
    timeout 30 python3 -I tests/codex_discovery.py
    PDA_BROWSER=/path/to/chromium python3 -I tests/browser.py
    actionlint .github/workflows/validate.yml

The Codex check launches a local metadata service in an empty temporary home. The browser check needs the Playwright Python package. For Playwright-managed Chromium, set PDA_MANAGED=1 instead of PDA_BROWSER. Do not use optimized Python settings that disable test assertions.

## Phase 6–7 historical local results
- 24 core and 11 reliability tests passed on CPython 3.10.22, 3.12.16 and 3.13.5. This is 35 unique tests across three runtimes. Each runtime also checked all five industry packs.
- The reliability suite covers ambiguous JSON, BOM files, Unicode, invalid bytes, normalized state names, gated evaluation, repeatability, dates and URL syntax, and two deliberate package-integrity failures. URL syntax cannot establish that a claim is true.
- Three dashboard runs passed using local Chromium 131 and Playwright 1.62.0. See TEST-REPORT.md for the viewport and interaction scope.
- actionlint 1.7.12 checked workflow syntax. detect-secrets 1.5.0 scanned the extracted files offline. No remaining matches. Initial dependency-string match was the scanner version, not a credential.

## Phase 8 additions

The CI installer tree is locked with npm integrity metadata and Python development tools with Linux x86-64 wheel hashes. The three verified CSP digests are public, not credentials; any other secret scanner match fails CI. The security browser suite checks corrupted storage, literal text rendering and an observed CSP violation event. No hosted CI execution was claimed at that phase.

## CI and maintenance
The workflow is prepared for pull requests, pushes and manual runs. It grants read access to repository contents. Dependencies are installed on disposable runners. The core matrix covers three Python versions. Separate jobs exercise Skills CLI installation, secret detection and Playwright-managed Chromium with hash-locked Playwright 1.66.1. No publish, deployment or credential-requiring agent job is provided. The rc.1 private hosted CI run passed five jobs; its secrets job failed on generated Git checkout metadata. The rc.2 scanner excludes only the root Git metadata directory and verifies that ordinary and similarly named source files remain in scope. Hosted CI for rc.2 passed all six jobs and reported six action runtime warnings. rc.3 uses verified official checkout v7.0.1, setup-python v7.1.0 and setup-node v7.1.0 commit pins, all declaring Node 24. Automatic npm caching is disabled. Hosted rc.3 passed all six toolkit jobs without warnings. The initial public CodeQL scan identified a test-helper HTML regex; the rc.4 candidate replaces it with a standard-library parser and runs regression tests in the existing secrets job. Hosted rc.4 CI passed all six toolkit jobs on the branch and pull request, and all six again after the protected merge. CodeQL Actions and Python analyses passed; alert #1 was marked fixed on main via pull request #1. The stable-version metadata revision requires its own hosted validation before a release is published. See [Test report](TEST-REPORT.md) for the evidence and limits.

The package validator expects a clean checkout. Generate outputs outside the tree. When maintaining this release, inspect every changed path before refreshing SHA256SUMS. Include approved regular files except SHA256SUMS itself, exclude Git metadata, preserve LF endings and sort paths. Compare the release archive against a trusted external digest before distribution.
