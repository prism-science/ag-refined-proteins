#!/usr/bin/env python3
"""scripts/write_cards_1203.py REPO: write targets/<ID>/README.md for the nine models of the release of 2026-12-03 (step
S1203), the rows of those targets in the README results table, and their provenance entries. The numbers come from the
files in targets/<ID>/; the narrative is written here. Run from the repository root:
python3 scripts/write_cards_1203.py . ; then python3 scripts/build_index.py

S1203 is the model that the hierarchical multi-agent harness had in force for a target on 2026-12-03. Each S1203 model was
refined with a structured solvent field (not 7R2H and 8Q0R). Its R-free in the README table and in `score.json` (`after.r_free`)
is the value with the flat bulk-solvent mask, the way the deposited model and S0001 are scored; the card gives the value
with the field too. The cards of the other targets come from scripts/write_cards.py and are not changed here."""
import datetime, json, math, re, sys
from pathlib import Path

ROOT = Path(sys.argv[1])
STEP = "S1203"
SNAPSHOT = "2026-12-03"
HARNESS = ("prism-science/agentic-refinement, branch `manzuoni/sp-harness-nov03`: the hierarchical multi-agent harness (a Coordinator "
           "and workers for refinement, solvent, rotamers, connectivity and custom scripts), with the scorer and the tools of "
           "`manzuoni/nov03-consolidated`")

T = {
 "7KR0": dict(run="run 10 of the campaign of 2026-11-21, model 5.b", parent="S0144 (the release of 2026-11-05)",
   what="""Six complete conformers of the protein (altlocs A to F) with anisotropic ADPs, riding hydrogens, one water copy for each
conformer and a structured solvent field in place of the flat bulk-solvent mask. It starts from S0144 and went through ten
runs of the harness. The gains over S0144 came from the clash weight (240) with tighter restraint weights, the solvent field,
water picks with a hydrogen-bond partner, and repairs of single conformers.""",
   caveats=["Looser restraints do not help: the loosest setting tested gives 0.0010 of R-free and makes wE and the clash count two times larger. Beyond 0.9 Å the model fits to within the measurement error of the data.",
            "PDB 44PS, the reference model of these data, scored R-free 0.0657 on the same free set with the scorer of the earlier campaign."]),
 "8C5N": dict(run="run 7 of the campaign of 2026-11-21, model 8.a", parent="S0074 (the release of 2026-11-05)",
   what="""Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. It starts from
S0074. The gains came from one water for each conformer in place of the shared waters, a side chain of Lys185 moved onto the
rotamer of a sibling conformer, and occupancies of 0.8 for parts with negative difference density (Ser210-Gly211 and the ends of
Lys97, Arg132, Glu155 and Arg173).""",
   caveats=["26 atoms have conformer occupancies that add to about 0.8: the disordered parts named above. It is a decision of the run, tested against a control.",
            "168 water copies have an occupancy between 0.02 and 0.05."]),
 "7R2H": dict(run="run 5 of the campaign of 2026-11-21, model 8.a", parent="S0076 (the release of 2026-11-02)",
   what="""Eight complete conformers (altlocs A to H), anisotropic ADPs, riding hydrogens, the flat bulk-solvent mask. It starts from
S0076. The gains came from the clash weight (300), longer refinements (20 macro-cycles) and repairs of single residues.""",
   caveats=["A strong difference peak at Glu23/Lys25 that no ion or water explains stays in the map."]),
 "3TC7": dict(run="run 11 of the campaign of 2026-11-21, model 5.a", parent="S0123 (the release of 2026-11-05)",
   what="""Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. It starts from
S0123. The gains came from the removal of a false bond between Asn44 and an acetate (made by the automatic linking of the
refinement program), the solvent field, the clash weight with tighter restraint weights, and lower occupancies for the ligands.""",
   caveats=["Three residues (A 73, A 109, A 237) carry the residue names MET and MSE in different conformers.",
            "The identity and the direction of the acetate ACY 401 are not certain.",
            "The structured solvent field accounts for 0.020 of R-free on this target: with the flat mask the model scores 0.1554."]),
 "3AKQ": dict(run="run 1 of the campaign of 2026-12-01, model 6.e9", parent="S0001 (the re-refined deposited model), through a six-copy build",
   what="""Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. The model was
built from the deposited model in 48 hours: six copies of the re-refined model, then one run of the harness. The gains came
from the ensemble with anisotropic ADPs, the occupancies of four zinc ions and two chloride ions near His144, and three rounds
of water picking (peaks at 4.5, 3.5 and 3.0 σ with a hydrogen-bond partner, each round refined: 0.010 of R-free). After the
run, 16 water copies with an occupancy below 0.05 were removed with no refinement.""",
   caveats=["Difference peaks of 10 to 15 σ stay in the zinc and chloride cluster near His144; CL 196 is 2.06 Å from ZN 194, and its identity and occupancy are not certain.",
            "The best model with one conformer (anisotropic ADPs, the same recipe and solvent field) scores R-free 0.1427 with the field: a part of the gain over S0001 is the ADP model and the recipe, not the ensemble."]),
 "7LOE": dict(run="run 3 of the campaign of 2026-12-01, model 2.b3", parent="S0001 (the re-refined deposited model), through a six-copy build",
   what="""Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. The model was
built from the deposited model in 48 hours. The gains came from the ensemble with anisotropic ADPs, a completed side chain of
Asn116, three rounds of water picking (0.014 of R-free), and local repairs of Leu66, Arg96 and the two small ligands. After
the run, 17 water copies with an occupancy below 0.05 were removed with no refinement.""",
   caveats=["Run 3 was stopped at the end of the 48 hours before it chose its final model: model 2.b3 was scored by the run and chosen afterwards; the models the run had accepted score within 0.0006 of it.",
            "10 waters have a B-factor above 100; their removal raised R-free by 0.0006, so they are in the model.",
            "The best model with one conformer (anisotropic ADPs, the solvent field) scores R-free 0.1796 with the field."]),
 "6SYD": dict(run="run 3 of the campaign of 2026-12-01, model 2.d", parent="S0001 (the re-refined deposited model), through a six-copy build",
   what="""Six complete conformers (altlocs A to F), anisotropic ADPs, riding hydrogens, a structured solvent field. The model was
built from the deposited model in 48 hours. The gains came from the ensemble, four chloride sites that the deposited model
does not have, three poses of the ligand LYE 202 (bromophenol blue), and tighter restraint weights. The ligand is one copy
at the occupancy 0.595 in the deposited model. Here it has six copies (altlocs A to F), each at the occupancy 0.17: copies A, D
and E are in the pose of the deposited model, copy C is 1.8 Å from them, and copies F and B are two more poses, each placed with
a bromine on a difference peak of 16 to 18 σ. After the run, 4 water copies with an occupancy below 0.05 were removed with no
refinement.""",
   caveats=["The deposited model has R-free 0.2136 below its R-work 0.2147 on these flags: it was refined against its free reflections. S0001 (0.2305 here) is the fair start.",
            "The occupancies of the six ligand copies are held at the conformer share (1/6 each, bromines too) and are not refined: their sum is 1.0 against 0.595 in the deposited model, and the weight of each pose (4 : 1 : 1) comes from the six-conformer layout, not from a fit. The B-factors of the copies take up the difference (mean 15 to 24 for A, D, E; 29 for C; 32 for F; 51 for B).",
            "A difference peak of 9 σ stays at the bromine of the third ligand pose (copy B), and copy F has an RSCC of 0.82, among the lowest of the model.",
            "The species of the four added ions is the decision of the run from the neighbours and from tests against a control."]),
 "9H7J": dict(run="run 2 of the campaign of 2026-12-01, model 6.b4", parent="S0001 (the re-refined deposited model), through a six-copy build",
   what="""Six complete conformers (altlocs A to F), one isotropic B-factor for each atom (the anisotropic ADPs of the deposited
model were worse with six conformers), riding hydrogens, a structured solvent field. The model was built from the deposited
model in 48 hours. The gains came from the ensemble, water picks at 3.5 and 3.0 σ and the occupancy of one calcium ion.""",
   caveats=["The intensity statistics of the data are not normal (L-test Z 5.0) and the space group has no twin law: an R-free near 0.23 is probably the floor of these data.",
            "The ligand L01 sits on a two-fold axis at the occupancy 0.5, which keeps the weighted geometry energy high.",
            "The run after this one did not give a better model."]),
 "8Q0R": dict(run="run 6 of the campaign of 2026-12-01, model 5.a", parent="S0001 (the re-refined deposited model), through a three-copy build",
   what="""Three complete conformers (altlocs A to C): six conformers were worse on this target (25 778 reflections). TLS for each
chain, riding hydrogens, the flat bulk-solvent mask. The model is the three-copy model after one refinement with no agent,
then local changes only (rotamer fits, a peptide flip at Gly51-Phe52, local refinements): each whole-model refinement of it
cost 0.003 to 0.006 of R-free.""",
   caveats=["The gain of R-free is the smallest of the release: about two times the sampling error of the free set (1 213 reflections).",
            "The loop 48 to 52 has no clear density; Glu48, Asn49 and Phe52 are Ramachandran outliers in some conformers.",
            "A pseudo-merohedral twin law is possible for these data (twin fraction 0.02 to 0.09); no refinement used it."]),
}


def load(p): return json.loads(Path(p).read_text())
def fmt_int(n): return "{:,}".format(int(round(n))).replace(",", " ") if isinstance(n, (int, float)) else "n/a"
def num(x, f): return (f % x) if isinstance(x, (int, float)) else "n/a"


def molprobity(m):
    if isinstance(m.get("molprobity_score"), (int, float)):
        return m["molprobity_score"]
    try:
        c, ro, fav = m["clashscore"], m["rota_pct"], m["rama_favored_pct"]
        return 0.426 * math.log(1 + c) + 0.33 * math.log(1 + max(0.0, ro - 1)) + 0.25 * math.log(1 + max(0.0, 100 - fav - 2)) + 0.5
    except (KeyError, TypeError):
        return None


def metrics_of(t, recs, step):
    r = recs.get(step)
    m = dict(r["metrics"]) if (r and r.get("metrics")) else {}
    p = t / "refinement" / step / "score.json"
    if not m and p.exists():
        m = dict(load(p).get("after") or {})
    rp = t / "refinement" / step / "rescored.json"
    if rp.exists():
        for k, v in load(rp).items():
            if m.get(k) is None and k != "note":
                m[k] = v
    return m


def copies(m):
    if not m.get("copies"):
        return "n/a"
    if m["copies"] == 1:
        return "1" + (" (altlocs %s on some residues)" % m["altlocs"] if m.get("altlocs") else "")
    return "%d, altlocs %s" % (m["copies"], m["altlocs"])


def card(tid, c):
    t = ROOT / "targets" / tid
    e = load(t / "deposited/rcsb_entry.json"); prep = load(t / "data/prep.json"); run = load(t / "refinement/run.json")
    recs = {}
    for line in (t / "refinement/score_history.jsonl").read_text().splitlines():
        r = json.loads(line); recs[r["step"]] = r
    dep, base = metrics_of(t, recs, "S0000"), metrics_of(t, recs, "S0001")
    sc = load(t / ("refinement/%s/score.json" % STEP)); a, b = sc["after"], sc["before"]
    vp = t / ("refinement/%s/vault_read.json" % STEP)
    vault = load(vp) if vp.exists() else None
    res = e["rcsb_entry_info"]["resolution_combined"][0]; sg = e["symmetry"]["space_group_name_H_M"]
    cite = e.get("rcsb_primary_citation") or {}
    progs = ", ".join(dict.fromkeys(s["name"] for s in e.get("software", []) if s.get("classification") == "refinement"))
    ref = (e.get("refine") or [{}])[0]
    n_vault = run.get("n_vault") or (prep.get("bunker") or {}).get("n"); n_work = prep["n_work"]; n_free = prep["n_free"]
    vault_pct = 100.0 * n_vault / (n_work + n_vault) if n_vault else 0.0
    title = e["struct"]["title"].strip().rstrip(".")
    field = bool(a.get("solvent_field"))
    kind = "%s-conformer ensemble" % {3: "three", 6: "six", 8: "eight"}.get(a["copies"], str(a["copies"]))
    status = "improved" if a["r_free"] < b["r_free"] else "not below the re-refined model"
    L = []
    L.append("# %s — %s\n" % (tid, title))
    L.append("> In development. Refined by an agent that was prompted to follow a procedure based on Passmore et al. (2026), with PDB 44PS as the reference model; see the [citation](../../README.md#citation).\n")
    s = ("**Status: %s.** The released model (%s) is a %s with an R-free of %.4f on the deposited free set%s. The re-refined deposited model (S0001) "
         "scores %.4f with the same scorer, and the deposited model as scored (S0000) %s." % (
             status, STEP, kind, a["r_free"], " (%.4f with the structured solvent field of the refinement)" % a["r_free_solvent_field"] if field else "",
             b["r_free"], num(dep.get("r_free"), "%.4f")))
    if vault:
        vb, vf = vault["models"]["deposited_baseline"], vault["models"]["final"]
        s += (" **The vault was read on %s at this model** (the operator's read; %s held-out work reflections): R-vault %.4f → %.4f from S0001 to %s, "
              "against R-free %.4f → %.4f in the same read." % (vault["read_utc"][:10], fmt_int(vault["n_vault"]), vb["r_vault"], vf["r_vault"], STEP, vb["r_free"], vf["r_free"]))
    L.append(s + "\n")
    data_kind = "amplitudes" if prep.get("intensities_or_amplitudes") == "amplitudes" else "intensities"
    rows = [
        ("Resolution", "%g Å" % res), ("Space group", sg),
        ("Data", "%s (%s); %s reflections in the working files, %s work and %s free" % (data_kind, prep.get("data_labels"), fmt_int(prep["n_reflections"]), fmt_int(n_work), fmt_int(n_free))),
        ("Free set", "the deposition's own flags, inherited unchanged (%.2f %%); select / report halves %s / %s" % (100.0 * n_free / prep["n_reflections"], fmt_int(prep.get("n_select")), fmt_int(prep.get("n_report")))),
        ("Vault", "%s work reflections (%.0f %%) removed from every working file at preprocessing; %s" % (
            fmt_int(n_vault), vault_pct, ("read on %s at %s (the operator's read)" % (vault["read_utc"][:10], STEP)) if vault else "not read")),
        ("Deposited refinement program", progs or "n/a"),
        ("Released by the PDB", (e.get("rcsb_accession_info") or {}).get("initial_release_date", "")[:10]),
        ("Primary citation", "%s (%s %s)%s" % (cite.get("title"), cite.get("journal_abbrev"), cite.get("year"), ", DOI %s" % cite["pdbx_database_id_DOI"] if cite.get("pdbx_database_id_DOI") else "")),
        ("Harness", HARNESS), ("Run", "%s; parent %s" % (c["run"], c["parent"])), ("Phenix", "2.1-6048"),
    ]
    L.append("| | |\n|---|---|\n" + "\n".join("| %s | %s |" % r for r in rows) + "\n")
    L.append("## The three models on the same flags\n")
    L.append("S0000 is the deposited model as anonymised at preprocessing, and S0001 is that model after the common recipe (phenix.refine, 10 "
             "macro-cycles, three seeds, the median): the baseline of every comparison. The S0000 column is the record of the preprocessing. "
             "The S0001 and %s columns come from the scorer of the hierarchical harness with the flat bulk-solvent mask, geometry from "
             "MolProbity (hydrogens kept)%s. wE is the weighted geometry energy for each conformer; RSCC is the real-space correlation of "
             "each conformer of each residue with the work-only map.\n" % (STEP, "; the row below R-free gives the value with the structured solvent field that the refinement of %s used" % STEP if field else ""))
    def row(label, d, s1, rel): return "| %s | %s | %s | %s |" % (label, d, s1, rel)
    tab = ["| | Deposited as scored (S0000) | Re-refined (S0001) | This release (%s) |" % STEP, "|---|---|---|---|",
           row("R-free", num(dep.get("r_free"), "%.4f"), num(b.get("r_free"), "%.4f"), "**%.4f**" % a["r_free"])]
    if field:
        tab.append(row("R-free with the structured solvent field", "", "", "%.4f" % a["r_free_solvent_field"]))
    if vault:
        tab.append(row("R-vault (read %s)" % vault["read_utc"][:10], "", "%.4f" % vault["models"]["deposited_baseline"]["r_vault"], "%.4f" % vault["models"]["final"]["r_vault"]))
    tab += [
        row("R-work", num(dep.get("r_work"), "%.4f"), num(b.get("r_work"), "%.4f"), "%.4f" % a["r_work"]),
        row("Gap R-free − R-work", num(dep.get("gap"), "%.4f"), num(b.get("gap"), "%.4f"), "%.4f" % a["gap"]),
        row("Clashscore", num(dep.get("clashscore"), "%.1f"), num(b.get("clashscore"), "%.1f"), "%.1f" % a["clashscore"]),
        row("Rotamer outliers", num(dep.get("rota_pct"), "%.2f %%"), num(b.get("rota_pct"), "%.2f %%"), "%.2f %%" % a["rota_pct"]),
        row("Ramachandran outliers / favoured", "%s / %s" % (num(dep.get("rama_outliers_pct"), "%.1f %%"), num(dep.get("rama_favored_pct"), "%.1f %%")),
            "%s / %s" % (num(b.get("rama_outliers_pct"), "%.1f %%"), num(b.get("rama_favored_pct"), "%.1f %%")),
            "%.1f %% / %.1f %%" % (a["rama_outliers_pct"], a["rama_favored_pct"])),
        row("Bond RMSZ / angle RMSZ", "", "%s / %s" % (num(b.get("bond_rmsz"), "%.2f"), num(b.get("angle_rmsz"), "%.2f")), "%.2f / %.2f" % (a["bond_rmsz"], a["angle_rmsz"])),
        row("MolProbity score", num(molprobity(dep), "%.2f"), num(molprobity(b), "%.2f"), "%.2f" % a["molprobity_score"]),
        row("wE", "", num(b.get("holton_we"), "%.0f"), "%.0f" % a["holton_we"]),
        row("RSCC, mean / share below 0.8", "", "%s / %s" % (num(b.get("rscc_mean"), "%.3f"), num(b.get("rscc_below_0_8_pct"), "%.2f %%")),
            "%.3f / %.2f %%" % (a["rscc_mean"], a["rscc_below_0_8_pct"])),
        row("Conformers", copies(dep), copies(base), copies(a)),
        row("Atoms (of which H)", "%s (%s)" % (fmt_int(dep.get("n_atoms")), fmt_int(dep.get("n_h"))), "%s (%s)" % (fmt_int(base.get("n_atoms")), fmt_int(base.get("n_h"))),
            "%s (%s)" % (fmt_int(a["n_atoms"]), fmt_int(a["n_h"]))),
        row("Waters, occupancy sum", "%s, %s" % (fmt_int(dep.get("n_water_atoms")), num(dep.get("water_occ_sum"), "%.0f")),
            "%s, %s" % (fmt_int(base.get("n_water_atoms")), num(base.get("water_occ_sum"), "%.0f")), "%s, %.0f" % (fmt_int(a["n_water_atoms"]), a["water_occ_sum"])),
        row("ANISOU records", fmt_int(dep.get("n_anisou")), fmt_int(base.get("n_anisou")), fmt_int(a["n_anisou"])),
    ]
    L.append("\n".join(tab) + "\n")
    if ref.get("ls_R_factor_R_free") is not None:
        L.append("The entry's own header reports R-free %s and R-work %s on its own flags.\n" % (
            num(float(ref["ls_R_factor_R_free"]), "%.4f"), num(float(ref["ls_R_factor_R_work"]), "%.4f") if ref.get("ls_R_factor_R_work") is not None else "n/a"))
    L.append("## What the model is\n")
    L.append(c["what"] + "\n")
    L.append("Each change of a run was one step with a parent model, a refinement beside a control, the scorecard of the two and a verdict. "
             "No decision used held-out reflections of any kind, and every map that placed or moved an atom excluded the free set.\n")
    L.append("## Caveats\n")
    cav = []
    if vault:
        vb, vf = vault["models"]["deposited_baseline"], vault["models"]["final"]
        dv, df = vf["r_vault"] - vb["r_vault"], vf["r_free"] - vb["r_free"]
        cav.append("**The vault was read on %s at %s** (the operator's read; %s held-out work reflections that no refinement and no decision used): R-vault %.4f → %.4f "
                   "(%+.4f) from S0001 to %s, against R-free %.4f → %.4f (%+.4f) in the same read. %s" % (
                       vault["read_utc"][:10], STEP, fmt_int(vault["n_vault"]), vb["r_vault"], vf["r_vault"], dv, STEP, vb["r_free"], vf["r_free"], df,
                       "The vault confirms the gain." if dv < 0.5 * df else "The gain on the vault is less than half of the gain on the free set."))
    else:
        cav.append("**The vault has not been read at this model.**")
    if a["gap"] > b["gap"] + 0.002:
        cav.append("The gap between R-free and R-work is %.4f, against %.4f for the re-refined model." % (a["gap"], b["gap"]))
    cav += c["caveats"]
    cav.append("The geometry values of %s come from the scorer of the hierarchical harness (MolProbity clashscore, rotamers, Ramachandran, RMSZ of bonds and angles); bond and angle RMSD are not in its record." % STEP)
    L.append("\n".join("- " + x for x in cav) + "\n")
    L.append("## Files\n")
    files = [
        ("`model/%s_%s.pdb`" % (tid, STEP), "the released model, PDB"),
        ("`model/%s_%s.cif`" % (tid, STEP), "the same model as mmCIF (gemmi conversion)"),
        ("`model/%s_S0001.pdb`" % tid, "the re-refined deposited model (S0001): the baseline of every comparison"),
        ("`maps/%s_%s_map_coeffs.mtz`" % (tid, STEP), "map coefficients from the work reflections only%s: `2FOFCWT/PH2FOFCWT` and `FOFCWT/PHFOFCWT`" % (", with the structured solvent field of the model" if field else "")),
        ("`data/%s_data.mtz`, `%s_flags.mtz`, `%s_split.mtz`" % (tid, tid, tid), "the working data, the inherited flags, the select/report split; the vault is absent from all three"),
        ("`data/prep.json`, `split.json`", "how the files were built, with checksums and counts"),
        ("`deposited/%s.cif`, `rcsb_entry.json`" % tid, "the deposited model and the RCSB entry record, as fetched"),
        ("`refinement/%s/`" % STEP, "the released step: `FACTS.txt`, `score.json` (flat-mask values, the values with the solvent field, the read-path values), `change.json`, `scorecard.md` and `scorecard_S0001.md` (the scorecards of the harness for this model and for S0001), `read_path.json`%s%s" % (
            ", `run_summary.md` (the summary and the change log of the run)" if (t / ("refinement/%s/run_summary.md" % STEP)).exists() else "",
            ", `vault_read.json` (the read of the vault)" if vault else "")),
        ("`refinement/S0001/`, `S0000/`", "the baseline step and the deposited model as scored: facts lines and score records"),
        ("`refinement/score_history.txt`, `score_history.jsonl`, `scorecard.csv`, `steps.md`", "the steps of the earlier line of this target, to the parent of %s" % STEP),
        ("`refinement/metaparams.yaml`, `run.json`", "the metaparameters of that line and its state (the sealed vault's checksums)"),
        ("`validation/`", "phenix.clashscore, rotalyze and ramalyze logs of the released model (`*_%s.*`) and of the re-refined baseline (`*_S0001.*`)" % STEP),
    ]
    L.append("| Path | Content |\n|---|---|\n" + "\n".join("| %s | %s |" % f for f in files) + "\n")
    L.append("## Reproduce\n")
    L.append("Open the model with its map in Coot:\n\n```\ncoot targets/%s/model/%s_%s.pdb --auto targets/%s/maps/%s_%s_map_coeffs.mtz\n```\n" % (tid, tid, STEP, tid, tid, STEP))
    L.append("R-free with the flat mask can be checked with `phenix.model_vs_data targets/%s/model/%s_%s.pdb targets/%s/data/%s_data.mtz` "
             "(the flags are in the data file). The harness and its campaign scripts are in the harness repository named above; the runs of this "
             "model are not a single script: each run is a Coordinator that gives work to its workers and judges each step against a control.\n" % (tid, tid, STEP, tid, tid))
    (t / "README.md").write_text("\n".join(L))
    return {"id": tid, "res": res, "dep": dep, "a": a, "b": b, "vault": vault, "run": c["run"]}


def splice_rows(readme, info):
    m = re.search(r"(<!-- results-table:begin -->\n)(.*?)(<!-- results-table:end -->)", readme, re.S)
    if not m:
        raise SystemExit("README.md: no results-table markers")
    lines = m.group(2).strip("\n").split("\n")
    head, rows = lines[:2], lines[2:]
    keep = {}
    for r in rows:
        tid = re.search(r"\[([0-9A-Z]{4})\]", r).group(1)
        res = float(r.split("|")[2])
        keep[tid] = (res, r)
    for i in info:
        d, a = i["dep"], i["a"]
        keep[i["id"]] = (i["res"], "| [%s](targets/%s/README.md) | %g | %s | %s → **%s** | %s | %s | %s → %s | %s | %s |" % (
            i["id"], i["id"], i["res"], STEP, num(d.get("r_free"), "%.4f"), "%.4f" % a["r_free"], "%.4f" % a["r_work"], "%.3f" % a["gap"],
            num(d.get("clashscore"), "%.1f"), "%.1f" % a["clashscore"], "%.2f" % a["molprobity_score"], SNAPSHOT))
    body = "\n".join(head + [r for _res, r in sorted(keep.values(), key=lambda x: x[0])]) + "\n"
    return readme[:m.end(1)] + body + readme[m.start(3):]


def main():
    info = [card(tid, c) for tid, c in T.items()]
    readme = (ROOT / "README.md").read_text()
    (ROOT / "README.md").write_text(splice_rows(readme, info))
    prov = load(ROOT / "provenance.json")
    prov["exported_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for i in info:
        rec = prov["released"].setdefault(i["id"], {})
        rec.update({"step": STEP, "utc": SNAPSHOT, "run": i["run"], "harness_of_the_step": "the hierarchical multi-agent harness, branch manzuoni/sp-harness-nov03",
                    "rerefined_r_free_S0001": i["b"]["r_free"]})
        rec.pop("run_handle", None)
        v = i["vault"]
        if v:
            vb, vf = v["models"]["deposited_baseline"], v["models"]["final"]
            rec["vault_last_read"] = "%s at %s: R-vault %.4f (S0001 %.4f), R-free %.4f (S0001 %.4f) in the same read; %s held-out reflections" % (
                v["read_utc"][:10], STEP, vf["r_vault"], vb["r_vault"], vf["r_free"], vb["r_free"], fmt_int(v["n_vault"]))
        else:
            rec["vault_last_read"] = "not read at %s" % STEP
    (ROOT / "provenance.json").write_text(json.dumps(prov, indent=1) + "\n")
    print("cards written:", [i["id"] for i in info])


main()
