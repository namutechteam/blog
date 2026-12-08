---
layout: post
title: "Where co-folding actually stands: our PXR blind challenge entry"
date: 2026-11-30 05:00:00
lang: en
alt_url: /ko/blog/2026/pxr-blind-challenge/
description: We entered the OpenADMET PXR Blind Challenge with four public co-folding models and no training of our own. The ensemble placed in Tier 1 — statistically indistinguishable from the top entry.
tags: ["co-folding", "structure-prediction"]
categories: ["challenges"]
thumbnail: assets/img/post-pxr-oa-engagement.png
toc:
  sidebar: right
  collapse: expanded
---

Between March and July 2026, OpenADMET ran a blind challenge on the human pregnane X
receptor. Nearly 100 teams entered the structure track. We entered as NamuICT and
finished in Tier 1 — the group whose scores are not statistically distinguishable from
the top entry.

We did not train anything. Every model we used was public and run at inference only.
What we designed was the part around the models: how many structures to generate, and
how to pick one.

## The challenge

| | |
|---|---|
| Challenge | OpenADMET PXR Blind Challenge |
| Period | 17 March – 1 July 2026 |
| Structure track | ~100 teams |
| Test set | 184 new X-ray crystal structures |
| Primary metric | LDDT-PLI |
| Secondary metric | BiSyRMSD |
{: .table-plain}

The answers stayed sealed until the challenge closed. We submitted one pose per ligand
and saw nothing until the organizers scored us.

## Why PXR is hard

PXR is a xenobiotic sensor. Its job is to bind a wide range of unrelated compounds, and
its ligand-binding pocket is large and flexible enough to do that. Two consequences
follow for structure prediction.

A single reference structure is a poor template. The pocket that fits one ligand is not
the pocket that fits the next one, so docking into one crystal structure inherits that
structure's induced fit.

And model confidence becomes unreliable in exactly the cases that matter. When the
pocket can adopt many shapes, a model can be confident about a shape that is not the one
this ligand selects.

The organizers' own post-challenge analysis shows the cost of ligand flexibility across
every entry, not just ours.

{% include figure.liquid loading="eager" path="assets/img/post-pxr-oa-lddt-flexibility.png" class="img-fluid" alt="Per-compound LDDT-PLI by ligand rotatable bond count and by functional group presence, across all challenge entries" %}
<div class="caption">OpenADMET, <em>Fantastic Poses and Can We Even Find Them?</em> (2026),
Figure 3 [2]. CC BY 4.0. Median per-compound LDDT-PLI falls from about 0.80 at one
rotatable bond to about 0.39 at ten.</div>

## What we built

Four co-folding models, run at inference only:

| Model | Setting |
|---|---|
| AlphaFold3 | A50 + B5 + C5 + D5 template mix |
| Boltz-2 | A50 + B5 + C5 + D5 template mix |
| Chai-1 | default |
| ESMFold2 | default |

That produced a median of **155 poses per ligand** (range 139–212), **31,779 candidates**
in total across the 184 ligands.

Adding models is not automatically better. Measured on LDDT-PLI:

| Configuration | LDDT-PLI |
|---|---:|
| Chai-1 alone | 0.415 |
| Boltz-2 alone | 0.455 |
| ESMFold2 alone | 0.490 |
| AlphaFold3 alone | **0.502** |
| Three models | 0.499 |
| **Four models** | **0.512** |

Three models did *not* beat AlphaFold3 on its own. The fourth model is what pushed the
ensemble past the best single model. ESMFold2 was selected for 42 ligands, and on those
42 it scored 0.577 against AlphaFold3's 0.530 — it rescued cases the strongest model
missed.

The final selection spread across all four: Chai-1 51, AlphaFold3 46, Boltz-2 45,
ESMFold2 42. No model dominated.

## How we picked one pose

With 155 candidates per ligand and no answer key, selection is the whole problem.

We used what we call **z-hybrid**:

1. Within each model, take that model's most confident pose.
2. Convert each model's confidence to a z-score, so the four models are on one scale.
3. Submit the pose from whichever model has the highest z-score.

The second step is the point. Raw confidence values are not comparable across models —
each has its own distribution. Normalising per model first lets "this model is unusually
confident for this ligand" beat "this model always reports high numbers".

On top of that, eight ligands in the low-confidence tail went through a separate rescue
pass with Protenix.

## Results

The official leaderboard:

| | |
|---|---|
| LDDT-PLI | **0.5125 ± 0.0197** |
| BiSyRMSD | **3.8639 ± 0.2025** |
| Rank | 7 |
| Tier | **1** |
{: .table-plain}

The official structure leaderboard, Tier 1 in full [1]:

| Rank | Username | Tier | LDDT-PLI | BiSyRMSD |
|---:|---|---|---:|---:|
| 1 | willvith | Tier 1 | 0.5302 ± 0.0184 | 3.6476 ± 0.1735 |
| 2 | e-phy | Tier 1 | 0.5241 ± 0.0185 | 3.6936 ± 0.1714 |
| 3 | Radi | Tier 1 | 0.5226 ± 0.0191 | 3.7524 ± 0.1835 |
| 4 | bear | Tier 1 | 0.5179 ± 0.0180 | 3.7448 ± 0.1720 |
| 5 | xX-its-amit-Xx | Tier 1 | 0.5173 ± 0.0187 | 3.8006 ± 0.1919 |
| 6 | mittface | Tier 1 | 0.5159 ± 0.0187 | 3.8178 ± 0.1925 |
| **7** | **NamuICT** | **Tier 1** | **0.5125 ± 0.0197** | **3.8639 ± 0.2025** |
| 8 | TangerineTrees | Tier 1 | 0.5124 ± 0.0179 | 3.8245 ± 0.1722 |
| 9 | dargason | Tier 1 | 0.5118 ± 0.0176 | 3.8574 ± 0.1874 |
| 10 | ver228 | Tier 1 | 0.5114 ± 0.0183 | 3.8831 ± 0.1929 |
| 11 | dnan-ipd | Tier 2 | 0.5050 ± 0.0185 | 3.9038 ± 0.1804 |

Rank 11 is where Tier 2 begins. The spread across the whole of Tier 1 is 0.0188 in
LDDT-PLI, and every error bar in the table overlaps its neighbours.

### What Tier 1 means

The organizers did not rank by raw score alone. They bootstrapped the scores and tested
whether the differences between entries were statistically real, then grouped entries
into tiers. In their words:

> The top tier contains all continuous entries that were not found to be statistically
> distinct from the top entry, with the second tier starting at the first entry that was
> found to be statistically distinct.

Ten submissions landed in Tier 1. Rank 7 inside that group is a position in a score
ordering, not a measured gap — the organizers' own test says our result is not
distinguishable from rank 1.

This is the claim we care about: **a training-free ensemble of public models reached the
same statistical tier as the best entries in the field.**

## What the numbers also show

Scored as pose accuracy rather than LDDT-PLI, our submitted top-1 pose was within 2 Å of
the crystal structure for **56 of 184 ligands (30.4%)**. The median RMSD was 3.73 Å.

Tier 1 and 30.4% are both true, and the gap between them is the interesting part.

Breaking down where the correct poses went:

```
111  ligands had a correct pose somewhere in the candidate pool
 74  survived the per-model selection step
 56  survived the across-model selection step
```

More than half of the recoverable cases were lost in selection, not in generation. Going
further — of the 128 failures, **77 (60.2%) had a correct internal conformer sitting in
the pool that we did not submit**.

We had the answer and did not pick it.

That is a different problem from "the models are not good enough", and it needs a
different fix. We spent the months after the challenge trying to find that fix. The
next post covers what we tried and what happened.

---

## References

[1] OpenADMET. *It's the End of the PXR Challenge as We Know It (and I Feel Fine).*
3 July 2026. doi:[10.5281/zenodo.21786098](https://doi.org/10.5281/zenodo.21786098)

[2] OpenADMET. *Fantastic Poses and Can We Even Find Them? What We Learned About PXR
Structure Prediction in Our Recent Challenge.* 16 October 2026.
doi:[10.5281/zenodo.23408091](https://doi.org/10.5281/zenodo.23408091)

The card image for this post is the community-engagement chart from [1], CC BY 4.0.

Our submission: [github.com/chrisgyusik/PXR_challenge](https://github.com/chrisgyusik/PXR_challenge)
