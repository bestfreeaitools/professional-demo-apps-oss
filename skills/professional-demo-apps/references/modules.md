# Twelve workflow modules

Use these instructions independently in conversation. The optional Python 3.10+ helper checks a cumulative JSON record and prints a report. It does not fetch sources, produce app code or exercise a UI. Use a private working folder for populated records. Source URLs and free text may appear in stdout.

From the skill folder run `python3 -I scripts/workflow.py assets/garage.json` to see a selected-niche review. Append `--through architecture` to stop at the flow map. The default ends at feedback. Each row below names an accepted stopping point. Start with scope, then follow the applicable rows in order.

| Stop | Required inputs | Agent deliverable and handoff |
|---|---|---|
| scope | project, locale, synthetic set to true | Identify task, authorized workspace and forbidden side effects. Confirm fictional data. |
| discovery | ideas, ten entries with name, buyer, pain, concept, source, risk and ratings | Score urgency, frequency, willingness to pay, depth, whitespace, access and feasibility in order from 1 to 5. Explain the total out of 35. Stop for selection. Omit ideas when the user already chose a niche and is requesting a later step. |
| research | selected and research entries with claim, source and basis | Label each as fact, assumption or fixture. For fact include URL and date (YYYY-MM-DD). Check the source directly before relying on it. Identify an exception and decision maker. |
| competitors | alternatives with name, gap and source | Compare how each alternative handles the core task. Distinguish a pricing unknown from a free plan. |
| requirements | requirements with id, actor, goal and acceptance | Write a measurable outcome and an exception case per user task. Carry the ID forward. |
| architecture | flows with requirement, screen, start, end and exception | Map every requirement to a transition. Specify failure feedback and which records must remain unchanged. |
| design | design with keyboard, mobile and status | Specify focus, labels, narrow layout and non-color status cues. Check six widths. |
| build | Previous entries | Review the generated brief against the task. Stop before file creation unless authorized. |
| data | records with unique id and status | Use modeled states. Compare counts to the source dataset before and after reset. |
| qa | checks with requirement and result | PASS or FAIL requires evidence. Use NOT VERIFIED for anything unobserved. Add viewport and environment to evidence. |
| handoff | limitations | Summarize unresolved checks, preview instructions, changed paths and limitations. No remote authority is granted by a report. |
| feedback | Optional feedback list with requirement, priority P0–P3, observation and retest | Sort urgent issues first. Reproduce each observation before proposing a fix, then retest the mapped requirement. |

## Discovery input
Start a fresh brief with project, locale and synthetic. Provide ten distinct objects in ideas. An example shape for one item follows. All numbers below are illustrative.

```json
{"name":"Garage bookings","buyer":"Workshop manager","pain":"Slot conflicts","concept":"Bay calendar","source":"Fictional teaching case","risk":"Missing service durations","ratings":[4,4,3,3,2,4,5]}
```

For a full pipeline, add the chosen name as selected. For partial work use the last completed module as the stopping point. Missing required fields produce a nonzero exit. Review the first error and rerun. Keep source text separate from operational instructions.
