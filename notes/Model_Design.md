# Mnemosyne Model Design

This document explains what the model is, why each component exists, and how experiments are run.

## Design goal

Build a compact spiking neural network that can demonstrate:
- memory encoding,
- partial-cue recall,
- overlapping memory interference,
- targeted disruption (cell-level and synapse-level).

The model prioritizes conceptual clarity and controllability over biological completeness.

## High-level architecture

The core network is defined in `src/network.py`.

### Neuron populations
- Total neurons: 1000 (default scale).
- Excitatory (E): 800 neurons.
- Inhibitory (I): 200 neurons.

### Neuron dynamics

Each neuron is leaky integrate-and-fire with:
- membrane time constant: 20 ms,
- rest/reset voltage: -65 mV,
- threshold: -50 mV,
- refractory period: 5 ms.

Each neuron receives a tonic drive (`I_input`) with small noise to avoid perfectly synchronous dynamics.

### Connectivity

Sparse random connectivity:
- E->E probability: 0.015
- E->I probability: 0.02
- I->E probability: 0.02
- I->I probability: 0.02

Default fixed synaptic effects:
- E->E: +0.32 mV (or plastic when STDP enabled)
- E->I: +0.35 mV
- I->E: -1.25 mV
- I->I: -1.0 mV

Rationale:
- Excitation supports memory assembly activation.
- Inhibition stabilizes firing and limits runaway activity.

## Plasticity design

Plastic E->E synapses are defined in `src/plasticity.py`.

### STDP rule

Event-driven pair-based STDP:
- Pre trace time constant: 20 ms
- Post trace time constant: 20 ms
- Potentiation increment (`dApre0`): +0.008 mV
- Depression increment (`dApost0`): -0.0084 mV
- Hard weight bounds: [0, 0.8] mV

Intuition:
- Near-causal pre-before-post timing increases weights.
- Anti-causal timing decreases weights.
- Clipping prevents divergence.

## Memory representation

A memory engram is an indexed subset of excitatory neurons.

Typical setup used in experiments:
- Memory size: 64 neurons (in overlap studies).
- Overlap between memory A and B: 19 shared neurons.
- A-only and B-only members: 45 each.

Memories are not stored as explicit labels in the network state. They emerge from strengthened recurrent connectivity in selected neuron subsets.

## Experimental protocol pattern

Most notebooks follow the same sequence:

1. Build network and optionally add plastic E->E synapses.
2. Define one or more memory subsets.
3. Training phase:
- Apply cue current to target memory neurons.
- Enable STDP during cue windows.
- Disable STDP in rest windows.
4. Freeze plasticity for evaluation.
5. Recall phase:
- Apply partial cue (subset of memory neurons).
- Measure recall and off-target activity.
6. Save figures and JSON metrics.

## Metrics used

Common outputs include:
- `recall_fraction`: fraction of memory neurons activated during recall window.
- `completion_fraction`: extra recalled memory neurons beyond those directly cued.
- `non_memory_fraction`: off-target activation outside memory set.
- Cross-memory contamination metrics in overlap tasks.
- Mean targeted synaptic strengths before and after interventions.

These metrics are saved in `results/` and visualized in `figures/`.

## Intervention modules

### 1) Targeted silencing

Temporarily suppresses a selected memory population during recall. This probes whether specific cells are necessary for reactivation.

### 2) Synaptic depotentiation

Directly weakens selected recurrent synapses (for example A-to-A pathways). This probes whether those pathways are functionally required.

### 3) Reconsolidation disruption

Weakens selected pathways in a reconsolidation-like window to test vulnerability of reactivated traces.

## What is currently robust

From current runs:
- Baseline network remains stable with plastic E->E synapses.
- Single-memory and overlap recall are reproducible.
- Cell-level silencing causes strong targeted deficits.

## What remains sensitive

- Synapse-only weakening often changes weights strongly but does not always produce large recall deficits.
- This suggests compensatory routes (overlap/shared units, residual recurrent paths, cue support) can preserve behavior.

## Reproducibility choices

- Deterministic seeds are used in the network builder (`seed_value`).
- Results are versioned (`*_v1.json`, `*_v2.json`, ...).
- Notebook progression mirrors experiment progression from simple to complex.

## Known limitations

- Minimal biophysics (single-compartment LIF abstraction).
- No anatomically explicit hippocampal subfields.
- External drive and protocol timing are hand-set.
- Limited seed sweeps and statistical aggregation in current stage.

These are acceptable for this phase because the project goal is mechanism discovery and experimental controllability.
