# Professional Demo Apps v0.6.0-rc.2

**Draft release notes · local review candidate**

This revision corrects the CI secret scanner scope after the rc.1 private hosted run reported an unexpected finding in generated Git metadata. The scanner now excludes only the root Git metadata directory. A synthetic scope probe verifies that similarly named source files and ordinary source files still trigger detection. The three reviewed CSP digest exceptions and fail-closed report check remain unchanged.

No demo, industry pack, reviewer logic, dependency version or license has changed since rc.1.

Extract into a fresh directory, preserve custom templates separately and follow [INSTALL.md](INSTALL.md). See [TEST-REPORT.md](TEST-REPORT.md) and [COMPATIBILITY.md](COMPATIBILITY.md). rc.1 passed five of six hosted jobs; this revision has not been uploaded or run on GitHub. Live model behavior remains unverified.
