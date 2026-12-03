# 3TC7 — Crystal Structure of Engineered Protein. Northeast Structural Genomics Consortium Target OR62

> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).

**Status: improved.** The released model (S1203) is a six-conformer ensemble with an R-free of 0.1554 on the deposited free set (0.1356 with the structured solvent field of the refinement). The re-refined deposited model (S0001) scores 0.1841 with the same scorer, and the deposited model as scored (S0000) 0.1918. **The vault was read on 2026-12-03 at this model** (the operator's read; 780 held-out work reflections): R-vault 0.1885 → 0.1431 from S0001 to S1203, against R-free 0.1842 → 0.1369 in the same read.

| | |
|---|---|
| Resolution | 1.5 Å |
| Space group | P 31 2 1 |
| Data | amplitudes (FP,SIGFP); 40 272 reflections in the working files, 38 197 work and 2 075 free |
| Free set | the deposition's own flags, inherited unchanged (5.15 %); select / report halves 1 038 / 1 037 |
| Vault | 780 work reflections (2 %) removed from every working file at preprocessing; read on 2026-12-03 at S1203 (the operator's read) |
| Deposited refinement program | PHENIX |
| Released by the PDB | 2011-08-24 |
| Primary citation | Exploration of alternate catalytic mechanisms and optimization strategies for retroaldolase design. (J.Mol.Biol. 2014), DOI 10.1016/j.jmb.2013.10.012 |
| Harness | prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of `manzuoni/nov03-consolidated` |
| Run | run 11 of the campaign of 2026-11-21, model 5.a; parent S0123 (the release of 2026-11-05) |
| Phenix | 2.1-6048 |

## The three models on the same flags

S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. The S0001 and S1203 columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from MolProbity (hydrogens kept); the row below R-free gives the value with the structured solvent field that the refinement of S1203 used. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of each conformer of each residue with the work-only map.

| | Deposited as scored (S0000) | Re-refined (S0001) | This release (S1203) |
|---|---|---|---|
| R-free | 0.1918 | 0.1841 | **0.1554** |
| R-free with the structured solvent field |  |  | 0.1356 |
| R-vault (read 2026-12-03) |  | 0.1885 | 0.1431 |
| R-work | 0.1536 | 0.1400 | 0.1142 |
| Gap R-free − R-work | 0.0382 | 0.0441 | 0.0412 |
| Clashscore | 2.9 | 1.7 | 0.2 |
| Rotamer outliers | 1.36 % | 1.36 % | 1.22 % |
| Ramachandran outliers / favoured | 0.0 % / 98.0 % | 0.0 % / 98.0 % | 0.1 % / 95.9 % |
| Bond RMSZ / angle RMSZ |  | 0.42 / 0.63 | 0.24 / 0.53 |
| MolProbity score | 1.19 | 1.03 | 0.91 |
| wE |  | 525 | 166 |
| RSCC, mean / share below 0.8 |  | 0.961 / 0.39 % | 0.976 / 0.00 % |
| Conformers | 1 (altlocs AB on some residues) | 1 (altlocs AB on some residues) | 6, altlocs ABCDEF |
| Atoms (of which H) | 2 220 (0) | 2 346 (0) | 25 406 (12 375) |
| Waters, occupancy sum | 180, 180 | 306, 270 | 922, 230 |
| ANISOU records | 2 020 | 2 020 | 12 109 |

The entry's own header reports R-free 0.1930 and R-work 0.1580 on its own flags.

## What the model is

Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. It starts from
S0123. The gains came from the removal of a false bond between Asn44 and an acetate (made by the automatic linking of the
refinement program), the solvent field, the clash weight with tighter restraint weights, and lower occupancies for the ligands.

Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.

## Caveats

- **The vault was read on 2026-12-03 at S1203** (the operator's read; 780 held-out work reflections that no refinement and no decision used): R-vault 0.1885 → 0.1431 (-0.0454) from S0001 to S1203, against R-free 0.1842 → 0.1369 (-0.0473) in the same read. The vault confirms the gain.
- Three residues (A 73, A 109, A 237) carry the residue names MET and MSE in different conformers.
- The identity and the direction of the acetate ACY 401 are not certain.
- The structured solvent field accounts for 0.020 of R-free on this target: with the flat mask the model scores 0.1554.
- The geometry values of S1203 come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record.

## Files

| Path | Content |
|---|---|
| `model/3TC7_S1203.pdb` | the released model, PDB |
| `model/3TC7_S1203.cif` | the same model as mmCIF (gemmi conversion) |
| `model/3TC7_S0001.pdb` | the re-refined deposited model (S0001): the baseline of every comparison |
| `maps/3TC7_S1203_map_coeffs.mtz` | map coefficients from the work reflections only, with the structured solvent field of the model: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT` |
| `data/3TC7_data.mtz`, `3TC7_flags.mtz`, `3TC7_split.mtz` | the working data, the inherited flags, the select/report split; the vault is absent from all three |
| `data/prep.json`, `split.json` | how the files were built, with checksums and counts |
| `deposited/3TC7.cif`, `rcsb_entry.json` | the deposited model and the RCSB entry record, as fetched |
| `refinement/S1203/` | the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`, `run_summary.md` (the summary and the change log of the run), `vault_read.json` (the read of the vault) |
| `refinement/S0001/`, `S0000/` | the baseline step and the deposited model as scored: facts lines and score records |
| `refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md` | the steps of the earlier line of this target, to the parent of S1203 |
| `refinement/metaparams.yaml`, `run.json` | the metaparameters of that line and its state (the sealed vault's checksums) |
| `validation/` | phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_S1203.*`) and of the re-refined baseline (`*_S0001.*`) |

## Reproduce

Open the model with its map in Coot:

```
coot targets/3TC7/model/3TC7_S1203.pdb --auto targets/3TC7/maps/3TC7_S1203_map_coeffs.mtz
```

R-free with the flat mask can be checked with `phenix.model_vs_data targets/3TC7/model/3TC7_S1203.pdb targets/3TC7/data/3TC7_data.mtz` (the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.
