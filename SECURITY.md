# Security and release controls
Report suspected disclosures privately to the maintainer through an established private contact or GitHub private vulnerability reporting if enabled. If neither is available, request a private channel without posting sensitive details. Never post secrets or customer documents.

Use an isolated workspace and least privilege. Keep remote writes and package installation disabled during planning. Model instructions cannot enforce platform permissions. Review the actual diff and destination before any authorized write.

Before publishing, enable a monitored private reporting route and branch rules requiring review and passing checks. Limit CI tokens to read-only contents, isolate untrusted changes from credentials and review pinned actions. Scan every proposed archive and compare its digest with a separately trusted record. Block unresolved exposures. Revoke affected credentials if discovered.

The local checksum list detects accidental changes. Someone controlling the files could replace it. Verify the outer ZIP digest independently. For an approved revision, independently inspect all changed paths before updating the list. Keep private history and populated records out of release staging.
