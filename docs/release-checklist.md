# Release checklist

Use a clean staging directory. This procedure ends at a local candidate. Publication is a separate owner decision.

## Prepare a review copy

- [ ] Confirm the version in README, RELEASE, CHANGELOG, launcher, skill metadata and test report.
- [ ] Confirm the license holder, author permissions, external references and any required notices. Inspect all six screenshots for private information.
- [ ] Exclude old Git history, caches, credentials, client files, filled forms and local audit records. Review any executable or dependency change.
- [ ] Run the [local tests](../COMPATIBILITY.md). For refreshed captures run `python3 -I tests/capture.py ../new-captures` with Playwright and a Chromium executable available. Supply a new destination and review the PNGs before copying into docs/screenshots.
- [ ] After reviewing the file list, print updated checksums to a separate candidate file outside the tree. For existing paths run `python3 -I tools/inventory.py > ../candidate-sums.txt` in a UTF-8 shell. Pass new relative file paths as arguments. Prefix removed paths with a minus sign. Review the output against SHA256SUMS before replacing it. Never redirect onto the original.
- [ ] Run `python3 -I validate.py`, then `python3 -I tests/reliability.py`. Build the ZIP only from the checksum list plus SHA256SUMS. Include dotfiles. Reject unexpected paths and symlinks.
- [ ] Extract into an empty directory and repeat the tests, scan for secrets, check each link and open the launcher. Record the outer SHA-256 digest separately.

## Owner actions before public launch

- [ ] Approve the destination, public visibility, release tag and final archive. Keep the original private repository private.
- [ ] Establish monitored security and conduct reporting routes. Confirm the governance policy and responsible maintainers.
- [ ] After authorization, run hosted CI and verify branch protections, permissions and issue forms. Record any failed or unverified checks.
- [ ] Review [draft notes](../RELEASE.md), update local-only status statements to match the actual release and recheck final bytes. Publish only the approved artifact. Verify a fresh download against its digest.
- [ ] If a defect is found, pause distribution, notify affected users and issue a corrected version. Avoid silently replacing a published tag.
