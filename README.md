# Professional Demo Apps

Turn a small-business workflow into a testable, static prototype with a coding agent. Start from a brief, map the decisions people make, and check the result against fictional records.

**v0.6.0** · [Quickstart](docs/quickstart.md) · [Screenshots](docs/gallery.md) · [Agent compatibility](COMPATIBILITY.md) · [Release notes](RELEASE.md) · [MIT](LICENSE)

![Apex workshop board with four service bays, eight fictional jobs and a £1,240 quote total](docs/screenshots/garage-management.png)

## Try a working example

Extract the ZIP, then open **START.html** in a browser. No account, server or API key is needed. On GitHub, download the repository first. The HTML links below open source files in the repository view.

| Workspace | Try this on the sample day | Expected result |
| --- | --- | --- |
| [Juniper · Dinner service](examples/restaurant/index.html) | Request six seats at T01 | The host sees the two-seat limit |
| [Fieldwork · Repair dispatch](examples/property-maintenance/index.html) | Assign Rae a second 09:00 visit | The original job stays assigned |
| [Apex · Garage bookings](examples/garage-management/index.html) | Move a scheduled job through service | Counts change while the total quoted stays the same |

Reset restores the sample day and removes local edits. Storage depends on your browser and file location. Use fictional data only. These demos simulate one-hour slots on one day. They have no shared database, access control, live messaging or payment processing.

## Build a prototype with your agent

[Install the complete skill folder](INSTALL.md) in a test project, then try this request.

> Plan a booking board for a fictional independent garage. Map a double booking, show how the advisor recovers, and define one acceptance test. Stop before writing files.

Review the proposal before authorizing a build. The skill covers [12 workflow stages](skills/professional-demo-apps/references/modules.md), from choosing a niche to reviewing feedback. Its [ten templates](skills/professional-demo-apps/assets/templates/) cover research, architecture, design, test evidence and handoff. A build request does not grant permission to push or deploy.

## Check a structured brief

The optional reviewer runs with Python 3.10+ and the standard library. From the extracted project root run

```sh
python3 -I validate.py
python3 -I skills/professional-demo-apps/scripts/workflow.py industry-packs/garage-management.json --through data
```

Expect eight sample jobs across three states. See the [walkthrough](docs/quickstart.md) for the smaller three-request fixture and common errors. The reviewer checks consistency. A person must verify the sources and inspect the working UI.

## Explore and contribute

- [Five industry briefs](industry-packs/README.md) include salon and retail planning exercises.
- [Architecture](docs/architecture.md) explains how the skill, reviewer and demonstrations fit together.
- [Test report](TEST-REPORT.md) distinguishes local validation, hosted results for the audited baseline and remaining limitations.
- [Contributing](CONTRIBUTING.md) · [Community conduct](CODE_OF_CONDUCT.md) · [Governance](GOVERNANCE.md) · [Support](SUPPORT.md) · [Report a security issue](SECURITY.md)
- [Change history](CHANGELOG.md) · [Roadmap](ROADMAP.md) · [Release checklist](docs/release-checklist.md)
