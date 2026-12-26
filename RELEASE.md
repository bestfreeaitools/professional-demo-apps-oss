# Professional Demo Apps v0.6.0-rc.3

**Draft release notes · local review candidate**

The previous candidate passed all six private hosted CI jobs. The workflow nevertheless reported Node 20 action-runtime warnings. This revision replaces checkout, setup-python and setup-node with verified full commit pins from their official releases, whose action metadata declares Node 24. Automatic package-manager caching is explicitly disabled for the portability job. The local launcher version is brought into agreement with the skill metadata and release documents.

The three dashboard implementations, industry packs, reviewer logic, dependency locks and MIT license are unchanged. The previous secret scanning scope correction and reviewed CSP digest checks remain in place.

Extract into a fresh directory, preserve custom templates separately and follow [INSTALL.md](INSTALL.md). See [TEST-REPORT.md](TEST-REPORT.md) and [COMPATIBILITY.md](COMPATIBILITY.md). This candidate has not been uploaded or executed on GitHub. Live model behavior remains unverified. The new hosted checks and warning count must be confirmed on the exact approved commit.
