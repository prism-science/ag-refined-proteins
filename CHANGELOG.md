# Changelog

## 2026-12-03 — nine models from the hierarchical multi-agent harness (S1203); five new targets; the vault read on each

Branch `manzuoni/12-3-26`. Each S1203 model is the model in force on 2026-12-03, when the runs were stopped. R-free below is
with the flat bulk-solvent mask, re-refined (S0001, the same scorer) → released; R-vault is the operator's read of 2026-12-03,
S0001 → S1203, where S1203 is read with its solvent field (compare it with the R-free with the field on the card).

- 8C5N: 0.1288 → 0.0874 (parent S0074). R-vault 0.1471 → 0.0961. One water for each conformer, occupancy 0.8 for disordered ends.
- 7KR0: 0.1087 → 0.0703 (parent S0144). R-vault 0.1049 → 0.0688. Clash weight, tighter restraint weights, the solvent field.
- 7R2H: 0.1347 → 0.0894 (parent S0076). R-vault 0.1343 → 0.0910. Eight conformers.
- 3TC7: 0.1841 → 0.1554 (parent S0123). R-vault 0.1885 → 0.1431. A false ligand bond removed; the solvent field.
- 3AKQ (new, 0.97 Å): 0.1810 → 0.1143. R-vault 0.1842 → 0.1095. Six conformers, three rounds of water picking, ion occupancies.
- 7LOE (new, 1.01 Å): 0.2042 → 0.1430. R-vault 0.2029 → 0.1312. Six conformers, three rounds of water picking.
- 6SYD (new, 1.1 Å): 0.2305 → 0.2016. R-vault 0.2324 → 0.1978. Three poses of the brominated ligand in six copies at 1/6 each (not refined occupancies), four chloride sites.
- 9H7J (new, 1.3 Å): 0.2612 → 0.2438. R-vault 0.2650 → 0.2542: the vault confirms less than half of the gain on the free set.
- 8Q0R (new, 1.55 Å): 0.2607 → 0.2469. R-vault 0.2644 → 0.2525. Three conformers; the smallest gain.

The five new targets were taken from the deposited model to S1203 in 48 hours (2026-12-01 to 2026-12-03). The models of the
release before this one (S0144, S0074, S0076, S0123) left the tree; their step records stay in `refinement/`. 9ARN, 1LZ8, 4QO4
and 3QUE are not changed. `scripts/write_cards_1203.py` writes the nine cards and their README rows.

## 2026-11-05 — 7KR0, 8C5N and 3TC7 refreshed: the clash term

- 7KR0: S0112 (R-free 0.0725, clashscore 12.7, wE 575) → S0144 (0.0728, clashscore 5.8, wE 386), run Tff1b3f_x. B to
  occupancy for conformers with a high side-chain B (S0120, S0135) and the nonbonded (clash) term at weight 40 (S0144),
  chosen over seven rounds of parallel levers with the gate advisory and a Referee deciding (the exploratory harness of
  prism-science/agentic-refinement, PR #70, branch `manzuoni/nov03-consolidated`, commit 62eeafa). phenix.refine sets
  the weight to 16 at d_min ≤ 1.2 Å, not the 100 documented; weights 110 to 300 cut the clashscore to 2.5 to 3.9 for 3
  to 8σ of R-free and are not released. Conformer-B outliers rose from 50 to 191; the card says so.
- 8C5N: S0065 (R-free 0.0875, clashscore 14.8, wE 741) → S0074 (0.0889, clashscore 1.2, wE 309), run T5f59f1_nqh: the
  clash term at 300 (S0067), B to occupancy (S0072) and the clash term at 1000 (S0074).
- 3TC7: S0108 (R-free 0.1504, clashscore 9.0, wE 707) → S0123 (0.1553, clashscore 0.8, wE 322), run T431c8e_nqh: the
  clash term at 300 (S0116: 0.1521 / 3.5) then 1000 (S0123), against Phenix's default of 100 at 1.5 Å.
- 7R2H is as released on 2026-11-02. On 7R2H the hydrogens refined individually (S0085) lowered the
  clashscore but its R-free did not reproduce when re-refined (0.0949 recorded, 0.0962 in the control arms), so S0076
  stays. 1LZ8, 4QO4, 3QUE and 9ARN are as released on 2026-10-21.
- The vault was not read for this refresh; the 7KR0 card carries the read of 2026-10-22 (a sibling of this lineage).
  The old steps (7KR0 S0112, 8C5N S0065, 3TC7 S0108) are removed from `targets/`; tag `2026-11-02` holds them.

## 2026-11-02 — four targets refreshed with the model in force; the vault read of 2026-10-22 on every card

8C5N, 7KR0, 7R2H and 3TC7 are the models in force on their current lines on 2026-11-02 (the parent agent's choice;
the operator has not chosen between the two 7KR0 models). What changed since 2026-10-21, R-free re-refined → released:

- 8C5N: S0027 (0.0908) → S0065 (0.0875), run T5f59f1_oct28. Water occupancies held at the conformer share, the Coot
  water repairs, the conformer-B resets; waters in protein density 62 → 4, conformer-B outliers 20 → 3.
- 7KR0: S0053 (0.0726) → S0112 (0.0725), run Tff1b3f_oct28. Held waters, picks with the range-of-motion rule, the
  conformer-B resets; conformer-B outliers 95 → 50. The held Coot line's S0104 (0.0736, clashscore 8.4, the cleaner map)
  stays in the record on the pod.
- 7R2H: S0019 (0.0993) → S0076 (0.0946), run Ta4f3f9_oct28. Eight conformers, TLS, the density-based conformer-B reset.
  A 24σ difference peak at Glu23/Lys25 that no ion or water explains stays; the card says so.
- 3TC7: S0061 (0.1475) → S0108 (0.1504), run T431c8e_oct29. The Coot side-chain repairs and one sixth selenomethionine
  at Met73, Met109 and Met237: a higher R-free, a cleaner map (the tallest peak 12.0 → 6.6σ, the deepest point −12 →
  −5.0σ); the operator's choice of 2026-10-29.
- 1LZ8, 4QO4, 3QUE and 9ARN are unchanged: their runs have had no accepted step since the release of 2026-10-21.

Every card and the README table carry the operator's vault read of 2026-10-22 (prism-science/agentic-refinement,
`docs/PLAN.md`): the vault confirms six targets within the sampling noise; on 1LZ8 (z +2.5) and 4QO4 (z +3.2) R-vault
rose while R-free fell, so their status is "lower R-free, not confirmed by the vault". For 8C5N and 7KR0 the model
read is a sibling of the released lineage. `docs/METHOD.md` gains the model checks and the repair kind of step (the
gate from 2026-10-27), and the held-water rule and the Coot repairs join the lever list; the cards' boilerplate says
that a repair may cost up to 2σ of R-free. The word `copy` is `conformer` in every document and card (the JSON keys of
the records, `copies` and `copy_b_outliers`, keep their names). `provenance.json` points at the harness branch
`manzuoni/oct28-trials`, commit 25ec394. The old released steps of the four targets are removed from `targets/`; commit
47d6123, the state before this refresh, holds them.

## 2026-10-22 — the citation of the method

The README now says what the repository is (in development) and where the method comes from: the agent was directly
prompted to follow a procedure based on the preprint of Passmore et al. (2026), with PDB 44PS as the reference model,
complemented with additions for an agentic workflow. The citation is in the README, in `docs/METHOD.md` and in
`CITATION.cff` (as the preferred citation). Every card carries one attribution line; the 7KR0 card compares the release
with 44PS on the same free set. The long harness description in the README is shortened.

## 2026-10-21 (d) — history flattened to one commit for the public release

At the operator's direction the repository's history was rewritten: one commit now holds the tree of `main` as it
stood after the release of the re-refined baseline (merge cb44d01). The earlier campaign's materials, the `release-*`
branches and every commit before this point are no longer in the repository; a private bundle holds them. One text
change beside the flattening: the operator's note in `targets/7KR0/refinement/run.json` no longer names a person. The
entries below describe the history that was flattened; their pull-request numbers and branch names refer to it.

## 2026-10-21 (c) — the re-refined baseline and the full geometry set

From the meeting of 2026-10-21: every comparison is now against the re-refined deposited model (S0001, the deposited
model after the common recipe), not the deposited model as scored; every score, the geometry included, is reported for
the baseline and for the released model. Each target gains `model/<ID>_S0001.pdb`, `refinement/S0001/` and `S0000/`
(facts and score records) and the baseline's clashscore, rotalyze and ramalyze logs under `validation/`. The cards
show the three models (S0000, S0001, released) side by side with clashscore, rotamer outliers, Ramachandran outliers
and favoured, bond and angle RMSD, MolProbity score, copies, atoms, waters and ANISOU counts. The README has two tables,
R-free and geometry, both re-refined → ours. `index.json` carries the same score block for the three models and the
status is against S0001. `scripts/write_cards.py` now writes the 7KR0 card too.

## 2026-10-21 — seven targets added: the hierarchical line's first full snapshot

Seven targets from the hierarchical refinement harness join 7KR0 (R-free on our flags, released / deposited): 8C5N
(0.75 Å, six-copy ensemble, 0.0908 / 0.1571), 7R2H (0.79 Å, six copies, 0.0993 / 0.1551), 9ARN (1.41 Å, single model,
0.2769 / 0.2944), 3TC7 (1.5 Å, six copies from the gap fork T431c8e_gap, 0.1475 / 0.1918), 1LZ8 (1.53 Å, two copies
with two chlorides, 0.2408 / 0.2826), 4QO4 (1.7 Å, single model with sulfates and the built loop 69 to 72, 0.2747 /
0.3133) and 3QUE (2.7 Å, single model under reference-model restraints to 3LFF, 0.2642 / 0.2901). Each comes with its
map coefficients from the work reflections, the working data and flags, the deposited model, the full step record, the
chain scripts with their logs, and the validation logs. The 7R2H and 8C5N runs were still going at export. The 3TC7
card states the fork's looser gap bounds and the main run's best under the standing bounds (S0042, 0.1540), whose
record ships beside it. No vault has been read in these runs. `scripts/write_cards.py` wrote the seven cards, the
README rows and the `provenance.json` entries from the files; `scripts/build_index.py` rebuilt the index and manifest.

Later the same day, at the operator's direction, `manzuoni/refinement` was merged into `main`: `main` now carries the
hierarchical line (eight targets). The earlier campaign's targets stayed on the `release-*` branches until the history
was flattened the same evening (entry (d)).

## 2026-10-19 — branch manzuoni/refinement: the hierarchical line starts here

One target, 7KR0, from the hierarchical refinement harness (`prism-science/agentic-refinement`, branch
`manzuoni/hierarchical_refinement`): the six-copy ensemble in force at step S0053 (R-free 0.0726 on the deposited flags;
the deposited model 0.1175 on the same flags), with its map coefficients from the work reflections, the working data and
flags, the deposited model, the full step record (54 steps, 15 accepted) and the validation logs. The earlier campaign's
five targets, the ensemble representations, the campaign documents and the pod scripts are removed from this branch;
they stay on `main` and the `release-*` branches. New `scripts/build_index.py` writes `index.json` and the manifest from
the new layout. README, METHOD and HOW_TO_USE rewritten for the new line.

## 2026-10-10 (b) — D582 caveat: free reflections in the decision maps

No file changes beyond text. Every ensemble R-free in `representations/7KR0/` (E035, E041, E048, E049) and the campaign's
single-model numbers were obtained with maps that included the free reflections (the mmtbx / phenix default). E050 measured
+0.0016 R-free of genuine leakage on one pick with R-work unchanged. Caveat added to the README tables; clean reruns E051–E053
are running and will replace the rows.

## 2026-10-09 — E048 / E049 blind replications (runs in progress)

`representations/7KR0/models/` gains the model in force at the end of each round of E049 (`scripts/portable/sixcopy_waters.py`
in the campaign repository, one phenix.python file, run blind from the deposited 7KR0): `E049_r1_aniso_water.pdb` 0.0856,
`E049_r2_aniso_water.pdb` 0.0789, `E049_r3_pick_cleanup.pdb` 0.0756, `E049_r4_pick.pdb` 0.0749 full R-free (independent scorer,
frozen flags), all with clashscore ≤ 4.9 and rotamer outliers ≤ 1.3 %; and `E048_r2_aniso_water.pdb` (the E044 harness driver
on the same start, 0.0838 after round 2). Trajectories under `representations/7KR0/trajectories/{e049_portable,e048_autosix}`.
Both runs were still going; the rows will be replaced by the final models. Every earlier row re-scored by the same scorer
(unchanged to five decimals). No single-model target changed.

## 2026-10-05c — E041 line R six-copy models added

`representations/7KR0/models/` gains the E041 line R models built from 7KR0: `E041_R4_S.pdb` (0.0680 full R-free, clashscore 26.7),
`E041_CJ_R4_p2.pdb` (after two clash-cleanup passes: 0.0689, clashscore 4.5) and `E041_CJ_R4_polish.pdb` (0.0690, clashscore 4.4), each
scored by the independent scorer on the frozen flags. `scripts/indep_rfree.py` updated to the campaign's split-aware scorer (E047);
the staging guard pins its new checksum. No single-model target changed.

## 2026-10-05 (b) — 7R2H and 8C5N added

Snapshot exported from the pod at 2026-10-05T08:15:10Z (`provenance.json`); release-time validation re-run on all five targets.
New: 7R2H (cyclophilin D, 0.79 Å) and 8C5N (CbpD, 0.75 Å), onboarded 2026-10-05 for the campaign's six-copy ensemble line (E044).
Both are released as their re-refined baselines, nothing credited:

- 7R2H: deposited 0.1546 → 0.1290 full R-free on the deposited free set (independent scorer); ten-seed re-refinement mean 0.1289.
  The gain is the protocol refining the 335 isotropic deposited waters anisotropically; the gap widens 0.011 → 0.014; rotamer
  outliers 0.00 → 0.73 %.
- 8C5N: deposited 0.1570 → 0.1533 (independent scorer); ten-seed mean 0.1533. Scored against the deposited amplitudes, not the
  intensities (campaign row D540). Rotamer outliers 2.3 % in both, above the campaign's cap.

3TC7, 3QUE and 7KR0: models unchanged; their ledger extracts and 3QUE's campaign noise floors refreshed (E043's fixed-weight
floor added under `validation/campaign/`).

## 2026-10-05 — canonical set only

The release now holds the campaign's canonical set: 3TC7, 3QUE and 7KR0. The other thirteen targets (1L6X, 1LZ9, 1N7E, 1V2X,
3DUT, 4QO4, 6CDX, 6UDY, 7DVR, 8IS2, 9ARN, 9D5U, 9D5Y) were removed from `targets/`; they remain in the 2026-10-03 release
(branch `release-20261003`). 7R2H and 8C5N, two ultra-high-resolution entries for the six-copy ensemble line, will be added
once onboarded. No model or number of the three kept targets changed.

## 2026-10-03 — 3TC7 and 3QUE refreshed; 7KR0 ensemble representations added

Snapshot of the standing records exported from the pod at 2026-10-03T18:36:33Z (`provenance.json`); release-time validation re-run
on all sixteen targets. Two records moved, both written by the campaign's graph search on 2026-10-03. On both, the held-back
report half improved little or not at all:

- 3TC7: full R-free 0.17276 → 0.17161 (ledger), report 0.16726 → 0.16769 (worse). Rotamer outliers 1.59 % at release time,
  above the campaign's 1.5 % cap. Campaign rows D517, D519.
- 3QUE: full R-free 0.25891 → 0.25246 (ledger), report 0.26441 → 0.26334. The intermediate record of D520 (report 0.25983) was
  superseded by a promotion that raised report by 0.0035; no decision row covers it yet. Rotamer outliers 4.29 % at release
  time (previous model 3.96 %). Campaign rows D518–D520.

The other fourteen models are unchanged; their validation logs were re-run. Caveats on the 3TC7, 3QUE and 7KR0 cards updated.

New section `representations/7KR0/`: the campaign's replication of Passmore et al. 2026 (Untangler, E035 → E035f → E035c →
E035d), six six-copy models with map coefficients, every model in its table re-scored with the independent scorer on
2026-10-03, stage trajectories and provenance. Not a released model (PROTOCOL §18.1). Reference: 44PS on the same flags 0.06566.

Scripts: `pull_from_pod.sh` now releases only the targets already in `targets/` (`AGRP_TARGETS` overrides) and no longer loses
chunks after the first (the chunk loop's `actl pod exec` read the rest of the chunk list from stdin); new
`pull_representations.sh`, `stage_representations_on_pod.py`, `build_representations.py`; `MANIFEST.sha256` covers
`representations/`. Campaign documents re-snapshotted at commit a590c774ea530eef2ebcbad4c2b58857aec1e062, adding
SPEC_GRAPH_SEARCH.md and thresholds_v9.yaml.

## 2026-09-29 — first release

Snapshot of the campaign's standing records as exported from the pod at 2026-09-29T16:09:02Z. Sixteen targets: 3TC7, 3QUE and
7KR0 from phase 1 (records of 2026-09-09 and 2026-08-28) and the thirteen phase-2 targets (records of 2026-09-17).
Release-time validation (independent scorer, phenix.model_vs_data, phenix.molprobity) run on the deposited and
released model of every target at export. Campaign documents snapshotted from prism-science/agentic-refinement at
commit f19b78076cefb62e21fc2cfefda03fd816164dfc.
