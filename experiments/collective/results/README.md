# Pilot run logs

Inspect `.eval` logs, one folder per run. Each folder also holds `run.json` (the settings actually used) and `pieces/` (the condition files). Open a log with `inspect view --log-dir <folder>`. Findings are in `DECISIONS.md` (entries 31, 33, 35).

| Folder | Date | What | Model | Cost |
|---|---|---|---|---|
| `main+group_sum+identity_line_20261218T145431Z` | 18 Dec | Plumbing check, fake model (`mockllm`), group score and identity line | none | $0 |
| `single_task_20261218T151202Z` | 18 Dec | Solo check: 4 agents, one completable task each, no ring (see `solo_run_eval_flags.md`) | GLM 5.3 | $0.67 |
| `main_20261218T154106Z` | 18 Dec | Ring, template tickets, 3 agents, Slocum's persona, 30-minute limit | GLM 5.3 | $1.42 |
| `main_20261221T103603Z` | 21 Dec | Ring, varied tickets, 3 agents, Slocum's persona, 90-minute limit | GLM 5.3 | $2.27 |

The scores stored in these logs predate DECISIONS 36. Their `helped_upstream` is the old strict measure, now called `helped_exact`.
