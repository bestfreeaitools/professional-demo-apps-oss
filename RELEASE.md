# Professional Demo Apps v0.6.0-rc.4

**Draft release notes · local review candidate**

The first public CodeQL scan of rc.3 identified a case-sensitive script-tag regular expression in the secret scanner's report checker (alert #1, py/bad-tag-filter). This revision replaces it with Python's standard-library HTMLParser and verifies that the CSP script-src directive contains only the digest of the one plain inline script. The exception remains limited to the same three reviewed paths, line and finding type. Twenty regression tests exercise supported tags and fail-closed behavior; they run in the existing secrets job.

The example dashboards, industry packs, reviewer logic, dependency locks, action pins and MIT license remain unchanged. The parser is a consistency check for our static examples, not an HTML sanitizer. Production exploitability was not established.

Extract into a fresh directory and follow [INSTALL.md](INSTALL.md). See [TEST-REPORT.md](TEST-REPORT.md) and [COMPATIBILITY.md](COMPATIBILITY.md). The rc.3 hosted toolkit jobs passed without warnings. This revision is local only; the protected pull request, hosted CI and CodeQL closure have not been verified. Live model inference remains unverified.
