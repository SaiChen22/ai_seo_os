# Session handoff · 2026-12-12

- ENG-03 complete on `chore/eng-03-project-skills`. [Project skills](../.agents/README.md) are pinned at local commit `f182126`. No global changes or push. No skills were invoked to perform their advertised workflows.
- Milestone 2.5 remains the application baseline. Phase 3 is paused. The pre-existing working tree has unrelated deletions of application files, tests, configuration and ADRs, and edits to architecture, roadmap and backlog. Preserve those working changes. The skills commit and the documentation update exclude them.
- Offline checks verified 14 unique skills, their metadata, invocation policies and local links. A clean source export with the reviewed skills passed 54 Python tests with seven private checks skipped, 436 solver checks, both historical preview replays and synthetic simulation and stress runs. The separate local archive check matched five outputs. The modified working tree was not used for application regression.
- No active task. Resume OBS-01 only after explicit Phase 3 resumption. Actual demand, entry attribution and incremental traffic are still unverified. Spend and publication require approval.

## Reproduce

Run `ruby .agents/check.rb` at the repository root. For application checks, unpack `git archive HEAD` to a fresh directory and follow the [quick start and regression checks](../README.md) there with a populated offline environment. Never add private archive files to a source export. Run `.venv/bin/python -m scripts.check_archive` only on the authorized workstation.
