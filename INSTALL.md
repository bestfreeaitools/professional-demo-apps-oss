# Install and remove
See [tested project layouts](COMPATIBILITY.md) for the paths used by each installer target. The instructions below use Codex.

1. Extract the archive into a new directory. Compare its SHA-256 with the independently distributed release digest, inspect the contents and run `python3 -I validate.py` there (Python 3.10+).
2. Copy the entire `skills/professional-demo-apps` directory into a test project's `.agents/skills/` directory. If that name exists, stop and compare versions before replacing anything.
3. Confirm `.agents/skills/professional-demo-apps/SKILL.md` has LICENSE, references and assets alongside it. Start a fresh compatible coding-agent session. Try the planning example in [README](README.md).
4. If automatic discovery fails, point the agent to the extracted SKILL.md and ask it to resolve resource paths relative to that file. Record the host and version before reporting compatibility.
5. To remove, delete only the copied skill folder after checking for local edits. No global install, external design dependency or token is required by the package itself.
