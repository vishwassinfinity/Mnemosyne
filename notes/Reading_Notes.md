# Reading Notes

This document translates the current reading stack into practical guidance for the Mnemosyne model.

## How to read these notes

For each paper/theme, we track:
- Main idea in plain language.
- Why it matters for our model.
- What we implemented (or should implement) because of it.

## Big picture synthesis

Across foundational and review papers, the recurring message is:
- Memories are distributed across sparse but specific engram cells.
- Recall can be triggered by partial cues through recurrent structure.
- Overlap between engrams creates both generalization and interference.
- Directly manipulating engram cells often has larger behavioral effects than subtle synaptic manipulations.

This matches current project behavior: targeted silencing yields strong effects, while synaptic weakening often yields weaker immediate behavioral deficits.

## Foundational engram papers

### Josselyn, Kohler, Frankland (2015), Finding the engram

Plain-language takeaway:
- An engram is a physical substrate of memory, involving specific neurons and synapses.

Model relevance:
- Motivates explicit memory indexing (memory A, memory B) as neuron subsets.

Current mapping:
- Implemented as selected excitatory populations with training-specific stimulation.

### Liu et al. (2012), Optogenetic stimulation of hippocampal engram activates recall

Plain-language takeaway:
- Activating tagged engram cells can drive memory expression.

Model relevance:
- Supports cell-level causal tests (activate/silence defined groups and observe recall changes).

Current mapping:
- Targeted silencing experiment directly mirrors this causal style in reverse.

### Han et al. (2009), Selective erasure of fear memory

Plain-language takeaway:
- Specific interventions can selectively degrade a memory trace.

Model relevance:
- Motivates selective disruption protocols rather than global network damage.

Current mapping:
- Synaptic depotentiation and reconsolidation-disruption notebooks attempt selective weakening.

### Josselyn and Tonegawa (2020), Memory engrams: recalling the past and imagining the future

Plain-language takeaway:
- Engrams are dynamic and can be updated, linked, and modified over time.

Model relevance:
- Supports experiments with overlap and reconsolidation-style perturbation.

Current mapping:
- Overlap recall and reconsolidation disruption reflect this dynamic engram view.

### Guskjolen et al. (2023), Encoding, consolidation, retrieval, and forgetting

Plain-language takeaway:
- Memory has multiple phases and each phase has distinct vulnerabilities.

Model relevance:
- Encourages phase-specific manipulations (during training, during recall, after reactivation).

Current mapping:
- STDP on/off schedule and post-training perturbation windows are first steps in that direction.

## Reconsolidation and fear-memory update papers

### How Fear Memory is Updated: From Reconsolidation to Extinction

Plain-language takeaway:
- Reactivated memories are not static; they can be weakened, updated, or replaced depending on conditions.

Model relevance:
- Justifies reconsolidation-disruption protocols where targeted pathways are weakened after reactivation.

Current mapping:
- Implemented in `notebooks/reconsolidation_disruption.ipynb`.

### Advances in fear memory erasure / Memory trace for fear extinction

Plain-language takeaway:
- Erasure-like outcomes are often partial and context-sensitive rather than absolute deletion.

Model relevance:
- Interprets small or mixed recall drops not as failure, but as evidence of compensation and redundancy.

Current mapping:
- Consistent with current results where synaptic weakening is strong but recall reduction can remain small.

## Computational modeling papers in this repo

### Dynamic and selective engrams emerge with memory...

Plain-language takeaway:
- Selective engram structure can emerge from local learning rules in recurrent circuits.

Model relevance:
- Supports using sparse recurrent STDP as primary memory mechanism.

Current mapping:
- Core mechanism in `src/plasticity.py`.

### Selective inhibition in CA3 and stable memory

Plain-language takeaway:
- Inhibition is not only stabilizing; it shapes specificity and competition.

Model relevance:
- Motivates explicit E/I architecture and inhibitory pathways in all experiments.

Current mapping:
- Implemented by separate inhibitory population and fixed inhibitory projections.

### Can sleep protect memories from catastrophic forgetting

Plain-language takeaway:
- Offline periods can protect or reorganize traces.

Model relevance:
- Suggests adding structured offline replay/sleep phases in future.

Current mapping:
- Not yet implemented; current rest phases are simple no-cue intervals.

## What the literature predicts versus what we observe

Predicted by literature:
- Cell-level manipulations should produce clear causal effects.
- Overlap should induce interference without necessarily destroying both traces.
- Synaptic modifications may need sufficient strength/context to alter behavior.

Observed in our results:
- Strongly confirmed: targeted cell silencing causes major targeted recall drop.
- Confirmed: overlap introduces measurable cross-memory interference.
- Partially confirmed: synaptic weakening is measurable but behavior can remain resilient.

## Priority reading-to-model action items

1. Add multi-seed statistics to evaluate whether weak synaptic-intervention effects are robust.
2. Add phase-specific reconsolidation windows (for example short vs long reactivation).
3. Add stronger/selective pathway targeting rules for depotentiation.
4. Add replay/sleep-like offline dynamics to test protection vs interference.
5. Track context cues explicitly to compare reconsolidation vs extinction regimes.

## Suggested paper-note template for future entries

Use this mini-template when adding new papers:

- Citation:
- One-sentence claim:
- Biological mechanism:
- Modeling implication:
- Concrete code experiment to add:
- Expected metric change:
- Decision: adopt now / backlog / reject:
