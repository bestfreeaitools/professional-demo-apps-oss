# First run in five minutes

## 1. Reproduce a booking conflict

Extract the whole project, open [the launcher](../START.html) locally and choose Apex. On an untouched day there are four scheduled jobs, two in service and two ready.

1. Choose **New job card**. Enter “Lyra · Tyres”, Bay 01, 09:00 and £100.
2. Save. The conflict warning should leave all eight jobs unchanged.
3. Switch to 17:00 and save again. Expect nine jobs and £1,340 quoted.
4. Search for Lyra, choose **Start service**, then **Mark ready**. The quote stays in the day total. Clear the search and reset the workspace.

[Compare screenshots](gallery.md). If a browser restricts local storage, use a local-only preview in a disposable copy of this folder.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Visit `http://127.0.0.1:8000/START.html`. Stop the server with Ctrl+C. File and HTTP previews have separate storage.

## 2. Read a planning fixture

From the root, run

```sh
python3 -I skills/professional-demo-apps/scripts/workflow.py skills/professional-demo-apps/assets/garage.json
```

This small teaching case has three requests. One is booked and two are pending. Its QA field reads NOT VERIFIED and the handoff withholds remote permission. It is separate from the eight-job browser example.

## 3. Adapt one workflow

Copy a [brief](../industry-packs/) outside this package. Keep its requirement ID linked to a flow and a QA check. Change a goal and its acceptance criterion, then rerun the reviewer with the copy's path. To test the guard, give a record an unknown status. Expect a nonzero exit and “unknown record state”. Restore a modeled status and review again.

For an agent-assisted build follow [installation](../INSTALL.md). Specify a disposable output directory and allowed actions. Use the [QA checklist](../skills/professional-demo-apps/assets/templates/QA-CHECKLIST.md) to record the results separately. Editing a brief never regenerates the bundled HTML automatically.

## Troubleshooting

| Symptom | First check |
| --- | --- |
| The launcher shows code | Extract the archive and open the local HTML file in a browser |
| Python command missing on Windows | Use `py -3` in place of `python3` with a supported interpreter |
| A linked resource is missing | Copy the whole skill folder, including assets and references |
| Integrity check fails on a fresh download | Compare the archive digest with a trusted copy, then extract into an empty folder. Avoid regenerating hashes to mask changes |
| A browser test cannot launch | Confirm the Playwright package and browser executable described in [compatibility](../COMPATIBILITY.md) |
