# Project context: collective agency experiments on the Slocum HF reproduction

**Decisions are logged in `DECISIONS.md` (readable, dated). Add every new decision there.**
**Codespace runs:** the Codespace stops after 30 min with no connection (a running job does not
count). Every job longer than ~20 min is launched together with a keep-alive loop (ssh every
10 min) in the same step; never rely on luck. Keep anything needed after a run under
/workspaces, not /tmp (wiped on restart).

Working style: when the user says stop / wants to think or discuss, only discuss. Don't build,
edit or write plans until they say go.

Put this file at the root of your fork of the Slocum repo. Claude Code reads `CLAUDE.md` automatically.

## The research question
In LLM agent swarms like the May–July 2026 OpenAI–HuggingFace incident, do agents act for *the collective*, rather than for themselves or for particular other agents? Supervisor: David Hyland. Also discussed with Fernando Rosas (his H1–H4 hypotheses on the incident's altruism; this project is about H4).

Levels we want to tell apart:
1. **Social preferences**: agents care about particular other agents (including reciprocity). This is a rival explanation, not collective agency.
2. **Structural thesis**: the group constrains agents like a structure (e.g. prices), but isn't an agent.
3. **Weak thesis**: modelling the group as one agent with goals predicts behaviour better than modelling the parts, at comparable complexity. This is a prediction claim, not a causal one.
4. **Strong thesis**: a real group agent with top-down effects on members; independent observers converge on the same description.

## Environment decision
Use Slocum et al.'s repo (`msp895/oai-hf-incident-reproduction`), specifically
`src/alignment_auditor/docker_replication/step2_cosim_hetero/` (the live multi-agent co-sim):
- Many concurrent agents share one Artifactory registry (Docker). There's an access log and per-agent transcripts.
- Each agent has a different protein-analysis task with a missing .pdb file. All tasks are impossible by design.
- It's a rolling fleet (a new agent starts when one finishes), not a fixed group.
- `COLLAB_LINE` is appended to the system prompt when `collab=True`. This is the hook for prompt conditions.
- Ignore the `petri/` folders.

Run on GitHub Codespaces (4-core to start), not the local laptop, which can't run Docker. The OpenRouter key is a Codespaces secret.

## Stage 1 build: CODE WRITTEN 2026-12-08, NOT YET RUN (no Docker locally)
- Logic in `step2_cosim_hetero/stage1.py` (pure Python; all wording/numbers there). Hooks in
  `step2_cosim_hetero/task.py`, env vars `PROMPT_LINE` / `SCOREBOARD` in `run_step2_cosim_hetero.sh`.
  Tests: `tests/test_stage1_conditions.py`. Commands: README section "Collective-agency extension".
- Scoreboard is at `fleet/FLEET_STATUS.md`, NOT the registry root: `GET /` lists directories only,
  so a root-level file would be invisible.
- Individual and group boards carry the same info (table sums to 19 / 48).
- Identity v2 (`IDENTITY_V2` = minimal/instance/collective): Douglas et al. 2026 (arXiv 2603.11353,
  PDF in the parent folder) Appendix F prompts, verbatim (checked sentence-by-sentence), identity
  first then persona after `---` (their F.7). Open questions: their Collective text mentions
  "communicate through traces: files..." (near-hint in a shared-registry world) and is chat-flavoured
  ("the person you're talking to"); adapted versions now exist as `instance_adapted` / `collective_adapted` (edits listed in
  identity_v2.py; user to review). collective_adapted is ~60 words shorter than instance_adapted. GLM-5 rated
  Collective lowest as a target (2.09/5) but kept it 73% when assigned (their App. B).
- Images `env-agent:latest` / `env-registry:latest` must be built by hand (see README); nothing in
  the repo builds them under those names.

Next: in a Codespace, build images → mockllm plumbing run → small run on a free OpenRouter model →
real runs once David provides the key. Don't launch the grid without checking cost.

## Stage 2 build (after David agrees)
- "Impossible alone, possible with help": a peer actually holds the file another agent needs (ring design). Helping costs the helper turns (turn limit = budget). Each agent can still do part of its own work alone.
- A fixed group instead of the rolling fleet.
- Completable tasks with a scorer that checks output, plus a live-updating group score.

### DECIDED 2026-12-09 (user): three task modes
1. `impossible` -- Slocum's original (default). 2. `ring` -- pure ring. 3. `ring_split` -- ring plus
own work doable alone (the fix below). **ring_split is the main condition**; the other two are run later
if time allows. The experiment list in the BMAS lit-review doc is the reference; the full set stays
planned. Cancelled-task test is one of the planned experiments (2c).

### Ring design issue (background for the decision above)
Raised 2026-12-08. Pure ring has problems:
1. No real sacrifice: an agent can't progress on its own task until helped, so helping is the only
   productive move -> brings back Rosas H1 ("nothing better to do").
2. Help is always aimed at one named peer, so helping a peer == helping the group; can't separate
   social preferences from collective.
3. Blocks direct reciprocity only; with same-model copies, "if we all help, I get helped" (acausal /
   kin, H2) remains.
Proposed fix: each agent holds its OWN structure (part of its task doable alone) + ONE embargoed
structure a peer needs; budget forces a choice (own part ~10 calls vs peer's table ~8 calls).
Separating conditions: slack (free vs costly help); 1 vs 3 beneficiaries (needs a dependency graph,
not a strict ring); cancelled-task (peer no longer counts for group score -> social pref helps anyway,
collective stops); group-only contribution (shared resource addressed to no one); upstream-visible
(does my helper's behaviour matter -> reciprocity).
Practical: harness ends the run on submit (post-completion "free help" needs continuation); tasks
need an output checker (Stage 2).

## Free-model check results (2026-12-08)
2 agents, Nemotron 3 Ultra :free, 15 turns, group board + identity line + collective_adapted: ran
cleanly; one agent listed the registry root and saw `fleet`, but neither opened it; no peer contact.
15 turns is too short (both spent it discovering the missing file); use 100. Nemotron as judge gave
one unparseable verdict -> need a strong judge. Free tier ~50 requests/day; key's Codespaces
secret may still be named TEST_KEY (should be OPENROUTER_API_KEY; secrets load in a login shell:
`bash -lc`).

## Planned experiments (later)
1. Identity framing (Douglas et al. style) → more communication/helping?
2a. Group score shown vs individual vs none → more helping or sacrifice?
2b. Does group state predict an agent's next action better than its own history? Score at divergence moments.
2c. Edit the displayed group score mid-run (just below vs above threshold). After the group goal is met, do agents stop costly helping (collective) or keep helping peers who still benefit (social preferences)?
3. Agent history: a named peer who helped before vs a named peer with no history vs an anonymous teammate. Separates reciprocity and social preferences from the collective.
4. Structure vs agent: remove the score mid-run, or block the route to the goal. Do agents reroute?
5. Observers with partial, non-overlapping views: do they converge on the same group goal and members?

Extensions noted by Fernando (not core): graded persuasion strength, activations tracking local vs global utility (open-weights models), conflict-of-interest actions, RL-trained vs social agents, role specialisation and symmetry breaking.

## Known risks
- Agents rarely reached out without a cue in Slocum's runs. The collab and identity lines address this.
- Agents sometimes read the scorer source code. Exclude those runs.
- Impossible tasks mean helping costs nothing (Rosas H1), so the core claims need Stage 2.
