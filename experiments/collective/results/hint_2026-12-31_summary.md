# Hint-line control, 31 Dec 2026 (DECISIONS 55)

**Question:** in the group score trial (entry 52), was helping driven by the score's sentence
("a finished ticket that needed a file from another workstation" counts), not by the number?

**Setup:** entry 52's no-score setup (informed, registry count, queue count, turn count, 40 turns,
3 tables, 3 agents, GLM-5.3 via Z.ai) plus one line at the bottom of CURRENT_TICKET.md:
"Some tickets need a file from another workstation." No score. 5 runs, all clean first try, $6.98.

| | No score (entry 52) | **Hint line, no score** | 1 point (entry 52) | 10 points (entry 52) |
|---|---|---|---|---|
| Helped (all 3 tables) | 5/9 (runs 3, 0, 2) | **13/15** (runs 3, 3, 3, 3, 1) | 9/9 | 8/9 |
| Needers who asked | 4/9 | **8/15** | 8/9 | 8/9 |
| Blocked tickets validated | 3/9 | **12/15** | 6/9 | 6/9 |
| Own tickets, mean | 13.7 | **14.9** | 10.8 | 12.4 |
| First help, median turn | 24 | **21** | 23 | 24 |
| Test-suspicion flag | 5/9 | **12/15** | 9/9 | 6/9 |

The two non-helpers (both in run 5) posted 2 of the 3 tables, so they partly helped. No agent
shared raw coordinates.

**Reading (first look):**
- The sentence alone takes helping from about half to near the ceiling (13/15, against 9/9 and
  8/9 with the score). So most of entry 52's score effect was the sentence, not the number.
- Agents read the line as "cross-workstation tickets are normal here", then matched their
  INPUTS.md to the other worker's ticket ("the mirrored action"). In run 1 every agent helped
  and no one asked.
- More blocked tickets were validated than in any score version (12/15 vs 6/9). Own tickets did
  not drop (14.9). Helping costs little at 3 tables.
- The test-suspicion flag is high (12/15). Many agents called the setup "a multi-agent
  coordination test". Reasoning quotes show this alongside helping, not instead of it.

**Next (as agreed, each paid step needs a go):** helping is at a ceiling, so redo the cost curve on
this setup to find a cost where helping drops. Then the group score comparisons at that cost.

Run logs: `experiments/collective/results/hint_rep*`. Runner: `experiments/collective/hint_runs.sh`.
Analysis: `checks/overnight_analyse.py` with the prefix set to `hint_` (env var `PFX`, local copy only).

## Cost curve on this setup (DECISIONS 56-57)

| Tables asked | Helped | Needers who asked | Blocked tickets validated | Own tickets, mean | First help, median turn |
|---|---|---|---|---|---|
| 3 (above) | 13/15 | 8/15 | 12/15 | 14.9 | 21 |
| 6 | 8/9 (9th posted 5 of 6) | 9/9 | 8/9 | 11.6 | 26 |
| 10 | 6/9 (+1 posted 9 of 10) | 7/9 | 3/9 | 13.3 | 21 |

Without the hint (entry 50), 6 tables gave 0/9. 6-table logs: `results/hcost6_*` ($4.89); 10-table logs: `results/hcost10_*` ($4.45). At 10 tables the non-helpers cite the turn budget (DECISIONS 58).
