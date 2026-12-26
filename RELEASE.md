# Professional Demo Apps v0.6.0-rc.1

**Draft release notes · local review candidate**

- Validate restored browser records and reject conflicting or malformed stored data.
- Apply a restrictive Content Security Policy to each demo and the launcher.
- Lock the external CI tool dependencies, with wheel hashes for Python 3.12 Linux x86-64 and npm integrity for the installer.
- Add browser security regression checks and a narrow secret scan exception for verified public script hashes.

Extract into a fresh directory, preserve any custom templates separately and follow [INSTALL.md](INSTALL.md). No storage migration is provided. See [TEST-REPORT.md](TEST-REPORT.md) and [COMPATIBILITY.md](COMPATIBILITY.md). The candidate remains unpublished; hosted CI, full cross-agent execution and repository settings are not verified.
