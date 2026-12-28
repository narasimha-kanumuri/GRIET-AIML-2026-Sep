# DAY 04 · STEP_08 — IPL tables sprint and exit (25 minutes)
**19 minutes sprint, 6 minutes exit.** The data are fabricated IPL-style practice records, not league statistics. Work independently: reuse the relationships you built today; the teacher does not distribute the reference code. **Method decision cue:** Choose a validated player lookup, then group runs *per player across matches*, then rank *within each team*. Ranking raw innings first would answer a different question.

## Understand the question before code (0–4 minutes)
A sports desk wants **one top total run-scorer per team**. The innings file holds `match_id`, `player_id`, `runs`—one row is one player's innings in one match. The players file maps `player_id` to `player_name` and `team`. **Predict:** is the best performer the player with the single highest match score, or the player with the most runs **across all matches**? Explain why these questions differ.

## Independent build (4–15 minutes)
1. Load *your* `ipl_innings.csv` (36 innings) and `ipl_players.csv` (12 players). Identify the shared key and check there is only one player-lookup row per `player_id`.
2. Attach each innings row to its player; preserve **all 36 innings** and check no unmatched players. Ask: if one player's name is missing, is silently dropping that innings fair?
3. Combine all three match runs for each player before ranking. Keep `team`, `player_id`, `player_name`, `total_runs` in the intermediate table. **Predict:** how many player totals should this produce? Explain one total by tracing its three source innings.
4. Within each team, order by highest `total_runs` first, then by *ascending* `player_id` for ties. Only **after** this ordering choose the first player in each team. Sort final four rows by team.

**Small invented example:** A scores 20 + 30 = 50; B scores 45 + 0 = 45. A wins on **total** despite B's higher single innings. Do not treat this example as a dataset record.

## Check and report (15–19 minutes)
5. Produce exact columns in order: `team`, `player_id`, `player_name`, `total_runs`. There must be **4 rows** (one per team). Check all player totals sum to all innings `runs` before you pick winners; **winner totals alone are not expected to equal all runs**. Record one integrity sentence.
6. On the teacher's roll 42, the winning player totals are Falcons 165, Royals 187, Strikers 152, Titans 167. Those are **demo-only**; do not copy them for your roll.

## Individual exit ticket (19–25 minutes)
Answer without code: (1) Why might an inner match silently drop a sale? (2) Which check stops one lookup key duplicating sales? (3) What does one grouped row represent compared with one sale row? (4) Why compare financial totals *before* making a chart?

**Checkpoint:** 4-row winner table, count/match evidence, runs reconciliation *before ranking*, tie rule, and four exit responses. **If stuck:** draw player P01's three innings; add them; then connect player to team; then repeat. Do not choose team winners from raw innings rows. **Next after class:** the separate Hospital OPD reverse homework; no teacher answer is included in your package.
