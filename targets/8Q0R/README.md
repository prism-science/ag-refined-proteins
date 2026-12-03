# 8Q0R — X-ray structure of MNEI mutant Mut9 (E23A, C41A, Y65R, S76Y)

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a three-conformer ensemble with an R-free of 0.2469 on the deposited free set. The re-refined deposited model (S0001) scores 0.2607 with the same scorer, and the deposited model as scored (S0000) 0.2661. **The vault was read on 2026-12-03 at this model** (the operator's read; 500 held-out work reflections): R-vault 0.2644 → 0.2525 from S0001 to S1203, against R-free 0.2584 → 0.2465 in the same read.

| | |
|---|---|
| Resolution | 1.55 Å |
| Space group | C 1 2 1 |
| Data | amplitudes (FP,SIGFP); 25 778 reflections in the working files, 24 565 work and 1 213 free |
| Free set | the deposition's own flags, inherited unchanged (4.71 %); select / report halves 607 / 606 |
| Vault | 500 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | REFMAC |
| Released by the PDB | 2024-02-07 |
| Primary citation | Structural insights and aggregation propensity of a super-stable monellin mutant: A new potential building block for protein-based nanostructured materials. (Int.J.Biol.Macromol. 2024), DOI 10.1016/j.ijbiomac.2023.127775 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 6 of the campaign of 2026-12-01, model 5.a; parent S0001 (the re-refined deposited model), through a three-copy build |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept). wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.2661 | 0.2607 | **0.2469** |
| R-vault (read 2026-12-03) |  | 0.2644 | 0.2525 |
| R-work | 0.2263 | 0.2187 | 0.1888 |
| Gap R-free − R-work | 0.0398 | 0.0420 | 0.0581 |
| Clashscore | 8.5 | 7.0 | 0.1 |
| Rotamer outliers | 4.60 % | 4.60 % | 3.05 % |
| Ramachandran outliers / favoured | 3.2 % / 93.1 % | 2.3 % / 93.1 % | 1.1 % / 91.8 % |
| Bond RMSZ / angle RMSZ |  | 0.50 / 0.67 | 0.42 / 0.65 |
| MolProbity score | 2.41 | 2.34 | 1.40 |
| wE |  | 550 | 265 |
| RSCC, mean / share below 0.8 |  | 0.905 / 8.25 % | 0.916 / 7.59 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 3, altlocs ABC |
| Atoms (of which H) | 1 906 (0) | 1 890 (0) | 9 962 (4 794) |
| Waters, occupancy sum | 202, 200 | 186, 166 | 365, 241 |
| ANISOU records | 0 | 0 | 4 803 |

The entry's own header reports R-free 0.2747 and R-work 0.2208 on its own flags.

## What the model is

Three complete conformers (altlocs A to C): six conformers were worse on this target (25 778 reflections). TLS for each
chain, riding hydrogens, the flat bulk-solvent mask. The model is the three-copy model after one refinement with no agent,
then local changes only (rotamer fits, a peptide flip at Gly51-Phe52, local refinements): each whole-model refinement of it
cost 0.003 to 0.006 of R-free.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 500 held-out work reflections that no refinement and no decision used): R-vault 0.2644 → 0.2525 (-0.0120) from S0001 to S1203, against R-free 0.2584 → 0.2465 (-0.0119) in the same read. The vault confirms the gain.
- The gap between R-free and R-work is 0.0581, against 0.0420 for the re-refined model.
- The gain of R-free is the smallest of the release: about two times the sampling error of the free set (1 213 reflections).
- The loop 48 to 52 has no clear density; Glu48, Asn49 and Phe52 are Ramachandran outliers in some conformers.
- A pseudo-merohedral twin law is possible for these data (twin fraction 0.02 to 0.09); no refinement used it.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/8Q0R_S1203.pdb` | the released model, PDB |
| `model/8Q0R_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/8Q0R_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/8Q0R_S1203_map_coeffs.mtz` | map coefficients from the work reflections only: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/8Q0R_data.mtz`, `8Q0R_flags.mtz`, `8Q0R_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/8Q0R.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/8Q0R/model/8Q0R_S1203.pdb --auto targets/8Q0R/maps/8Q0R_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/8Q0R/model/8Q0R_S1203.pdb targets/8Q0R/data/8Q0R_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
