# How the toolkit fits together

| Layer | Input | Output | Boundary |
| --- | --- | --- | --- |
| [Agent skill](../skills/professional-demo-apps/SKILL.md) | User request and allowed scope | Research, requirements and a prototype plan | Host permissions control actual tool use |
| [Reviewer](../skills/professional-demo-apps/scripts/workflow.py) | One local JSON brief | JSON on standard output or a validation error | No model or network calls |
| [Examples](../START.html) | Embedded fictional records | Single-day changes in a browser | Separate storage per workspace |
| [Checks](../tests/) | Clean project and test fixtures | Integrity, workflow, portability and browser results | No publication job |

## Trace one requirement

In the [garage brief](../industry-packs/garage-management.json), R1 protects an occupied bay. Its flow identifies the screen, state change and exception. The JSON reviewer checks that the reference resolves. The browser test attempts the collision, checks that totals stay unchanged and retries with a free hour. This second step is where the application rule is exercised.

## Extension points

For a new domain, start with a copy of a pack. Use stable IDs and typed status values. Declare the business rule and an exception. Derive metrics from records. Update the pack count and consistency tests deliberately when adding a sixth pack. A new HTML page needs an explicit launcher link, domain tests and reviewed sample data. The current example pages contain copies of their fixtures so they open offline. Keep those copies synchronized.

A skill installation needs only its own folder. Keep repository checks, examples and site-specific changes outside that folder. No external design software is bundled. See the [optional integration](../skills/professional-demo-apps/references/design.md).
