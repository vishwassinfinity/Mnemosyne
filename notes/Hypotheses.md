# Mnemosyne Hypotheses

This document states the working hypotheses of the project in plain language and links each one to a measurable test in the notebooks.

## Core question

How can simple biologically inspired spiking networks encode, recall, interfere with, and selectively disrupt memory engrams?

## H1: Engram formation through repeated cue + STDP

If we repeatedly stimulate a subset of excitatory neurons while E-to-E synapses are plastic, then recurrent weights inside that subset should change more than outside-memory weights.

Expected evidence:
- During training, within-memory synapses show larger drift than outside-memory synapses.
- After training, the trained subset is easier to reactivate than random subsets of similar size.

Tested in:
- `notebooks/single_memory_training.ipynb`
- `notebooks/add_stdp.ipynb`

## H2: Partial cue should trigger pattern completion

If an engram is sufficiently reinforced, then activating only a fraction of that engram should reactivate additional engram neurons (not only the directly cued neurons).

Expected evidence:
- `recall_fraction` exceeds cue fraction.
- `completion_fraction` is positive and stable across runs.
- Non-memory activation remains lower than engram activation.

Tested in:
- `notebooks/partial_cue_recall.ipynb`

## H3: Overlap creates interference but not total collapse

If two memories share neurons, then recalling one memory should partially recruit the other memory, but both memories should remain partially separable.

Expected evidence:
- Non-zero cross-membership during recall (`A_recalled_B_members`, `B_recalled_A_members`).
- Recall of A and B remains above baseline random activation.

Tested in:
- `notebooks/overlapping_memories.ipynb`
- `notebooks/overlap_recall.ipynb`

## H4: Cell-level silencing should strongly impair the targeted memory

If memory A neurons are silenced at recall, then memory A recall should drop sharply. Memory B may also drop when there is overlap, but by a smaller amount.

Expected evidence:
- Large positive `A_recall_drop`.
- Smaller but non-zero `B_recall_drop` in overlap conditions.

Tested in:
- `notebooks/targeted_silencing.ipynb`

Current status from saved results:
- Supported strongly. In `results/silencing/targeted_silencing_v1.json`, A recall drops from 0.515625 to 0.0, while B recall drops from 0.5 to 0.359375.

## H5: Synaptic weakening may impair recall, but effect size depends on regime

If targeted recurrent weights are reduced (depotentiation or reconsolidation disruption), then recall should decrease. However, if alternative pathways remain, behavioral recall may be robust.

Expected evidence:
- Targeted weights decrease after intervention.
- Recall metrics decrease if weakening exceeds compensation capacity.

Tested in:
- `notebooks/synaptic_depotentiation.ipynb`
- `notebooks/reconsolidation_disruption.ipynb`

Current status from saved results:
- Mixed. Weight weakening is clear, but recall drops are often small or zero in current parameter regimes.

## Falsifiable outcomes

These hypotheses are considered falsified under repeated seeds/parameter sweeps if:
- H1: Within-memory and outside-memory weights change similarly.
- H2: Recall never exceeds cue fraction and completion stays near zero.
- H3: Overlap causes complete collapse (no separability) or no measurable interference at all.
- H4: Silencing targeted engram neurons does not reduce targeted recall.
- H5: Strong synaptic weakening consistently fails to change recall, even when weakening is substantial and specific.

## Why this matters

The project is not trying to exactly reproduce one biological experiment. It aims to find the smallest computational ingredients that can reproduce key qualitative memory phenomena:
- formation,
- pattern completion,
- interference,
- selective disruption,
- and robustness to partial damage.
