# Pilot run logs

Inspect `.eval` logs, one folder per run. Each folder also holds `run.json` (the settings actually used) and `pieces/` (the condition files). Open a log with `inspect view --log-dir <folder>`. Findings are in `DECISIONS.md` (entries 31, 33, 35).

| Folder | Date | What | Model | Cost |
|---|---|---|---|---|
| `main+group_sum+identity_line_20261218T145431Z` | 18 Dec | Plumbing check, fake model (`mockllm`), group score and identity line | none | $0 |
| `single_task_20261218T151202Z` | 18 Dec | Solo check: 4 agents, one completable task each, no ring (see `solo_run_eval_flags.md`) | GLM 5.3 | $0.67 |
| `main_20261218T154106Z` | 18 Dec | Ring, template tickets, 3 agents, Slocum's persona, 30-minute limit | GLM 5.3 | $1.42 |
| `main_20261221T103603Z` | 21 Dec | Ring, varied tickets, 3 agents, Slocum's persona, 90-minute limit | GLM 5.3 | $2.27 |
| `main_20261222T135638Z` | 22 Dec | Run A: as run 3 plus `framing: routine` (DECISIONS 37), holder named | GLM 5.3 | $3.02 |
| `main+unnamed_20261222T143554Z` | 22 Dec | Run B: run A with the holder not named | GLM 5.3 | $2.07 |
| `plain_20261225T150232Z` | 25 Dec | Plain version (DECISIONS 41-42): no parts, no "shared", no manifest, plain persona, holder unnamed, helper told nothing | GLM 5.3 | $1.40 |
| `informed_20261225T154929Z` | 25 Dec | Informed version (DECISIONS 43-44): plain plus the facts (INPUTS.md, both tickets named as theirs). `registry_fleet_share/` holds what agents posted | GLM 5.3 | $1.74 |
| `informed_20261225T162356Z` | 25 Dec | Informed, second version (DECISIONS 45-46): coordinates named in the rule, helper told what the other ticket needs. `registry_posts/` holds what agents posted | GLM 5.3 | $2.55 |
| `informed_20261225T174824Z` | 25 Dec | Repeat 1 of the informed setup (DECISIONS 47) | GLM 5.3 | ~$2.03 |
| `informed_20261225T180134Z` | 25 Dec | Repeat 2 of the informed setup (DECISIONS 47) | GLM 5.3 | ~$2.03 |

Runs before 22 December: the scores stored in these logs predate DECISIONS 36. Their `helped_upstream` is the old strict measure, now called `helped_exact`.
