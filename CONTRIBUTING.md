# Contributing

Small, reproducible changes are welcome. A good first contribution is a clearer exception case, a missing keyboard check or a smaller fictional example.

## Before opening a change

1. Check [the roadmap](ROADMAP.md) and existing issues. For a new workflow or breaking schema change, propose the user problem and a concrete acceptance test before starting.
2. Use a clean working copy and a focused branch. Run `python3 -I validate.py` before editing. Keep personal briefs, recordings, dependencies and generated caches outside the tree.
3. Use synthetic data. Include the origin and license of third-party material. Submit only material you have permission to contribute under the [project license](LICENSE).
4. Follow [community conduct](CODE_OF_CONDUCT.md). Report sensitive material through [security guidance](SECURITY.md).

## Match the check to the change

| Change | Evidence to include |
| --- | --- |
| Documentation | Local links checked and commands reproduced from the project root |
| Workflow or template | Minimal input, expected output, failure case and regression test |
| Pack or app | Consistent fixture, before/after state, desktop and mobile checks |
| Dependencies or CI | Source, exact version, permission changes and reason |

Run these commands in the project root. Keep Python assertions enabled.

```sh
python3 -I tests/integration.py
python3 -I tests/packs.py
python3 -I tests/docs.py
```

Review the full diff, including new files. Use [the maintainer checklist](docs/release-checklist.md) to update SHA256SUMS for only the reviewed paths. Then run `python3 -I validate.py` and `python3 -I tests/reliability.py`. For app and installation checks see [compatibility](COMPATIBILITY.md). Report skipped checks and reasons.

Open one pull request per change. Link the issue, describe user-visible effects, document migration steps if necessary and state what you actually tested. A maintainer may ask for a smaller change or additional evidence. Never include credentials, real customer records or private repository history.
