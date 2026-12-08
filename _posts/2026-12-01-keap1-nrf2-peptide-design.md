---
layout: post
title: "Filters, not predictors: a prospective peptide design run at Keap1–Nrf2"
date: 2026-12-01 01:00:00
lang: en
alt_url: /ko/blog/2026/keap1-nrf2-peptide-design/
description: 530,299 sequences narrowed to 28 by structure, all 28 synthesised and measured. One worked, at an apparent IC50 of 120 nM. Then 14 analogues that passed the identical structural filters all came back inactive.
tags: ["peptide-design", "protein-design"]
categories: ["peptide design"]
thumbnail: assets/img/post-keap1-toc.png
toc:
  sidebar: right
  collapse: expanded
---

We ran a generative peptide design workflow against the Keap1–Nrf2 interface using only
public components, fixed it before any experimental data existed, and carried its complete
prioritised output to synthesis and measurement.

**One of the 28 designs inhibited the interaction**, at an apparent IC₅₀ of 120 nM under the
assay conditions used. Then 14 analogues built around that hit — all of which passed the
*identical* structural filters — came back with low inhibition.

{% include figure.liquid loading="eager" path="assets/img/post-keap1-toc.png" class="img-fluid" alt="530,299 ProteinMPNN sequences reduced to 5,118 then 28, all 28 synthesised and assayed; Comp11 and Nrf2 overlaid in the Keap1 groove; GLRLDPENGEWN at 96% inhibition" %}
<div class="caption">The paper's table-of-contents graphic [1].</div>

That contrast is the finding. In the authors' words: within this workflow the structure-based
steps "act as filters for structural plausibility rather than as predictors of inhibitory
activity."

## The target

Nrf2 is the transcription factor that switches on the antioxidant response. Keap1 holds it
down and marks it for degradation. Block the Keap1–Nrf2 interaction and Nrf2 is released —
which is why the interface is a long-standing target.

Nrf2 binds Keap1 through a short stretch of its own sequence. The seven-residue motif at
positions 77–83, **DEETGEF**, does most of the work, with Leu84 just after it. A 12-residue
native peptide spanning this region, `QLQLDEETGEFL`, is a strong binder on its own — in this
assay it inhibited 93% at 1 µM.

So the design problem is not "find a binder". A binder already exists. The problem is
whether a generative model can produce a *different* sequence that still binds.

## What was built

Five stages, each one narrowing the set, all from publicly available components.

| | Stage | Tool |
|---|---|---|
| 01 | Backbone-conditioned sequence generation | ProteinMPNN v1.0.1, weights `v_48_020` |
| 02 | Seven position and motif filters | — |
| 03 | Complex prediction, five models per sequence | Chai-1 0.5.2 |
| 04 | Intrapeptide H-bond + hot-spot contact filtering | PLIP 2.4.0 |
| 05 | Information-driven docking and refinement | HADDOCK3 2024.10.0b7 |
{: .table-plain}

ProteinMPNN generated 100,000 designs for each of seven Nrf2-derived backbones (10 to 16
residues) from PDB 4IFL. **530,299 of the 700,000 were unique.**

The seven sequence filters encode what is known about the recognition motif: keep Glu79 and
Glu82 within `ERHKY`, drop Thr80 outside `ASV`, require Gly81, and so on. Filter 6 removes
aspartimide-prone motifs (`DG`, `DS`, `DT`, `DN`) — a synthesis liability, not a binding one.
**Filter 7 excludes any sequence that kept the intact `ETGE` motif**, throwing away everything
that had simply rediscovered the native answer.

```
530,299   unique sequences
 43,146   after filters 1–5
 42,106   after filter 6   (aspartimide-prone motifs)
  5,118   after filter 7   (intact ETGE excluded)
     28   after structure-based filtering
```

{% include figure.liquid loading="eager" path="assets/img/post-keap1-fig8-cascade.png" class="img-fluid" alt="Figure 8: percentage of sequences retaining the native Nrf2 residue at positions 79, 80 and 82 at each retained checkpoint" %}
<div class="caption">Figure 8 of the paper [1]. (a) Native-residue retention at the three
recognition positions across the cascade; the shaded band marks filter 7. (b) The
structure-based steps, restricted to the six length classes of 10–15 residues for which the
set retained after docking was recovered (115 of 140 sequences).</div>

Panel (a) is the part worth sitting with. Glu79 retention climbs to 92% after filters 1–5,
then collapses — 29.7% after filter 7, 5.2% after docking, **3.8% in the selected set**. Glu82
moves the other way and ends at 100%. The cascade did not just reduce the pool; it steered it
toward sequences that give up Glu79 and keep Glu82.

Of the 140 docking models at the end, 28 peptides went to synthesis. The paper is explicit
that the cascade mixes scripted and visual stages — its Scheme marks them as scripted, mixed
computational/visual, and visual, with structural inspection done in ChimeraX. The final cut
was not a numerical threshold, so it is not exactly reproducible from the released files.
Everything before it is.

## What came back

All 28 were measured in a fluorescence-polarisation competition assay, alongside 14
resampled analogues, 2 single-alanine variants and the native Nrf2 12-mer — **45 peptides in
total**.

| | 1 µM | 10 µM |
|---|---:|---:|
| Above 50% inhibition, first round | **1 of 28** | — |
| Median inhibition, first round | 2.0% | — |
| Exactly 0% | 9 of 28 | — |
| `Comp11`, 12-mer `GLRLDPENGEWN` | **96%** | 92% |
| Second best (`Comp4`, 11-mer) | 14% | 26% |
| Native Nrf2 12-mer (`11a`, `QLQLDEETGEFL`) | 93% | 97% |
{: .table-plain}

`Comp11` reached an **apparent IC₅₀ of 120 nM** under the assay conditions used.

Two things are worth noting.

**The distribution is not a gradient, it is a gap.** Best 96%, second best 14%, nothing in
between, and a third of the set at exactly zero. This is not a ranking problem where the
order was nearly right — it is one hit and twenty-seven non-binders.

**`Comp11` no longer contains `ETGE`.** It carries an `ENGE` variant: aligned, `DPENGEWN`
against the native `DEETGEFL`. Filter 7 had removed every sequence that kept the native
motif, so the peptide that worked is a genuine alternative rather than a rediscovery.

## The analogues — where the real result is

After the first-round result was known, the hit was resampled. **14 analogues were designed
around `Comp11`, and all 14 satisfied the same Chai-1 and HADDOCK3 structural criteria that
had selected the active parent. None of them showed high inhibition.** The best reached 8% at
1 µM.

Two single-alanine variants of `Comp11` were also made, and both stayed active: `11b`
(`GLRLDPENGEWA`) at 91% and `11c` (`GLRLDPENGEAN`) at 80%.

So the parent tolerates single alanine substitutions, while 14 designs that look equally good
to the filters do not bind. That is the paper's central evidence, and it is a cleaner argument
than any correlation: the structural criteria cannot separate the active parent from 14
inactive relatives that pass the same tests.

## What the retrospective confidence analysis actually shows

Chai-1 confidence was never used as a selection cutoff in the original workflow. The authors
went back and asked what it would have said — across all 45 measured peptides, and across four
predictors rather than one.

{% include figure.liquid loading="eager" path="assets/img/post-keap1-fig4-scores.png" class="img-fluid" alt="Figure 4: ipTM from Chai-1, AlphaFold 3, Boltz-2 and Protenix-v2, plus HADDOCK3 score and PRODIGY delta-G, each against measured inhibition for 45 peptides" %}
<div class="caption">Figure 4 of the paper [1]. ipTM from one native-ranked representative per
predictor (A–D), HADDOCK3 total weighted score (E) and PRODIGY-predicted ΔG (F), each against
inhibition at 1 µM for the same 45 peptides. Deep teal marks the four peptides at ≥80%
inhibition.</div>

Spearman ρ across the 45 peptides (Table 4 of the paper):

| Metric | Chai-1 | AlphaFold 3 | Boltz-2 | Protenix-v2 | HADDOCK3 / PRODIGY |
|---|---:|---:|---:|---:|---:|
| ipTM | 0.484 | 0.681 | 0.609 | 0.613 | — |
| pTM | 0.112 | 0.653 | 0.648 | 0.625 | — |
| Interface PAE | −0.485 | −0.665 | −0.531 | −0.634 | — |
| Peptide pLDDT | 0.212 | 0.671 | 0.202 | 0.572 | — |
| Complex pLDDT | 0.210 | 0.726 | 0.336 | 0.660 | — |
| HADDOCK3 total | — | — | — | — | −0.022 |
| Electrostatic | — | — | — | — | −0.276 |
| van der Waals | — | — | — | — | 0.197 |
| Desolvation | — | — | — | — | 0.206 |
| PRODIGY ΔG | — | — | — | — | 0.248 |

**The confidence metrics are positively associated with inhibition** — ipTM at 0.48 to 0.68,
interface PAE negative as it should be since lower is better. The docking and energetic scores
are not: HADDOCK3 total sits at −0.022, essentially zero.

It would be easy to read the top rows as "ipTM works". The paper does not, and neither should
we, for reasons it states plainly:

- **The four peptides at ≥80% are `Comp11`, `11a`, `11b` and `11c`.** Three of those four are
  the hit and its two single-alanine variants; the fourth is the native Nrf2 peptide. The
  correlation is carried by one sequence background plus the natural ligand, not by 45
  independent observations.
- **The inhibition values come from two separate single-point screening experiments**, so
  between-experiment variability contributes to the pooled correlations.
- Most importantly, the 14 analogues sit inside this same analysis — they score well and do
  not bind. A positive rank correlation across the full set and a complete failure within the
  analogue series are both true at once.

## Scope and limitations

- `11a`, `11b` and `11c` share the `Comp11` sequence background and every measurement used
  the same FP format, so these results **do not independently establish direct or specific
  Keap1 binding**.
- Inhibition values are single-point screening measurements from two experiments, reported
  without dispersion estimates.
- The 140 → 28 step involved visual structural inspection and is not reproducible from the
  released files.
- The IC₅₀ is an apparent value under the stated assay conditions.

## What to take from it

The workflow did what it was built to do in a narrow sense: from 530,299 unique sequences, under
criteria fixed in advance, with every prioritised design synthesised and measured rather than
only the ones that looked good afterwards, it produced a Keap1 binder that does not reuse the
native motif. At 120 nM apparent IC₅₀ that is a real starting point.

What it did not produce is a way to tell which design will bind. Fourteen analogues cleared
the same structural gates as the hit and none of them worked. Confidence metrics that were
never used for selection correlate with activity across the full set, but that correlation
rests on four actives, three of which are the same peptide.

So the structural steps are filters — they remove implausible geometry, and the Glu79 collapse
from 29.7% to 3.8% shows them biting hard. They are not predictors. Treating a passing score
as evidence of activity is the mistake this dataset is built to prevent, and the way to find
out was to measure all 28 instead of the top few.

---

## References

[1] Prospective Execution of a Generative Peptide Design Workflow at the Keap1–Nrf2
Interface. *J. Chem. Inf. Model.* 2026. doi:[10.1021/acs.jcim.6c03049](https://doi.org/10.1021/acs.jcim.6c03049)
(published online 18 November 2026; volume and page not yet assigned). Figures 4 and 8 and the
table-of-contents graphic in this post are from that paper.

[2] Full structural output, deposited at Figshare.
doi:[10.6084/m9.figshare.33394336](https://doi.org/10.6084/m9.figshare.33394336)

[3] Code, filter counts and the 45-peptide dataset:
[github.com/namutechteam/Keap1-Nrf2-peptide-design](https://github.com/namutechteam/Keap1-Nrf2-peptide-design)

Third-party tools: [ProteinMPNN](https://github.com/dauparas/ProteinMPNN) (MIT) ·
[Chai-1](https://github.com/chaidiscovery/chai-lab) (Apache 2.0) ·
[PLIP](https://github.com/pharmai/plip) (GPL-2.0) ·
[HADDOCK3](https://github.com/haddocking/haddock3) (Apache 2.0)
