# Engineering backlog

Use one row per independently verifiable outcome. States are Todo, In Progress, Blocked, Review and Done. P0 precedes P1 and P2. Future branch names are proposals. A dash means no implementation commit yet.

| ID | Title | Priority | Status | Objective | Dependencies | Acceptance criteria | Branch | Commit |
|---|---|---|---|---|---|---|---|---|
| ENG-01 | Isolate the application | P0 | Done | Preserve history and make replay portable | Reviewed baseline | All original tests pass with archive, two previews match, private files retain hashes, clean export replays offline | refactor/repository-structure | be54666, 4dc930e |
| ENG-02 | Establish repository workflow | P0 | Done | Make sessions resumable | ENG-01 | Startup and completion rules documented, architecture matches code, roadmap and handoff linked, decision and recovery records verified | refactor/repository-structure | bd802f7 |
| OBS-01 | Validate portfolio entry accounting offline | P0 | Todo | Detect double counting before attributing lift | Phase 3 resumption | Known-truth fixtures cover a cross-host transfer, paid visit, crawler, direct, unknown and missing day. Count the eligible session once and reject incomplete inference. No live access. | obs/entry-accounting | — |
| DATA-01 | Reconcile a real baseline | P0 | Blocked | Establish measured scope | OBS-01, authorized aggregate export, host coverage and reporting timezone | Reconcile two complete windows by host and day, quantify exclusions, reconcile transfers and label gaps. No private rows in Git. | data/portfolio-baseline | — |
| EXP-01 | Freeze a prospective comparison | P1 | Blocked | Separate AI value from conventional action | DATA-01, eligible independent units, budget and decision horizon | Record the rule, wait arm, assignment seed, cutoff, failure handling, power, cost and persistence thresholds before exposure. Flag insufficient power. | exp/policy-comparison | — |
| EXEC-01 | Validate a reversible trial | P1 | Blocked | Protect users during evaluation | EXP-01, licensed facts, authorized surface and separate owner approval | Rehearse rollback, record exposure and coverage, enforce spend and stop rules. Require explicit approval before any publication. | exec/reversible-trial | — |
| LEARN-01 | Evaluate a policy revision | P2 | Blocked | Test generalization | EXEC-01 and independent follow-up data | Compare frozen and revised versions on held-out groups under equal constraints. Retain adverse results. Require independent review and rollback before promotion. | learn/frozen-comparison | — |
