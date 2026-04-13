# Mnemosyne

Mnemosyne is a computational neuroscience project that models memory engrams in recurrent spiking neural networks.

The project asks a practical question:

Can a compact, biologically inspired network reproduce key memory phenomena such as encoding, partial-cue recall, overlap interference, and selective disruption?

## Project goals

- Build a stable baseline E/I spiking network.
- Add E->E synaptic plasticity (STDP) for memory formation.
- Train explicit memory ensembles (engram-like subsets).
- Test pattern completion from partial cues.
- Study interference between overlapping memories.
- Compare cell-level silencing and synapse-level weakening interventions.

## What is in this repository

### Code

- `src/network.py`: Base network construction and parameters.
- `src/plasticity.py`: STDP synapse definition and defaults.
- `src/experiments.py`: Early experimental scratch code (not the main pipeline).
- `src/analysis.py`: Placeholder for analysis utilities.

### Experiments (notebooks)

- `notebooks/basic_network.ipynb`: Baseline E/I dynamics without learning.
- `notebooks/add_stdp.ipynb`: Introduces E->E STDP and verifies weight evolution.
- `notebooks/single_memory_training.ipynb`: Encodes one memory ensemble.
- `notebooks/partial_cue_recall.ipynb`: Tests pattern completion from partial cue.
- `notebooks/overlapping_memories.ipynb`: Creates two partially overlapping memories.
- `notebooks/overlap_recall.ipynb`: Quantifies recall and cross-memory interference.
- `notebooks/targeted_silencing.ipynb`: Silences memory A during recall to test necessity.
- `notebooks/synaptic_depotentiation.ipynb`: Weakens targeted recurrent pathways.
- `notebooks/reconsolidation_disruption.ipynb`: Reconsolidation-like targeted weakening.

### Outputs

- `figures/`: Experiment visualizations grouped by paradigm.
- `results/`: JSON metrics for saved experiment versions.
- `notes/`: Hypotheses, model design, reading notes, and lab log.

## Scientific framing in plain language

### Memory in this project

A memory is represented as a subset of excitatory neurons whose recurrent connections become selectively modified through repeated cueing under STDP.

### Recall in this project

Recall is tested by stimulating only part of that subset and measuring whether additional memory neurons become active (pattern completion).

### Interference in this project

Two memories can share neurons. This overlap can produce cross-activation, making one memory partially intrude on recall of another.

### Disruption in this project

Two disruption styles are used:
- Cell-level: silence target engram neurons during recall.
- Synapse-level: weaken selected recurrent pathways.

## Model summary

Default network scale:
- Total neurons: 1000
- Excitatory: 800
- Inhibitory: 200

Core neuron model:
- Leaky integrate-and-fire
- Rest/reset: -65 mV
- Threshold: -50 mV
- Time constant: 20 ms
- Refractory: 5 ms

Connectivity (sparse random):
- E->E: 0.015
- E->I: 0.02
- I->E: 0.02
- I->I: 0.02

STDP defaults (E->E plastic synapses):
- taupre = 20 ms
- taupost = 20 ms
- dApre0 = +0.008 mV
- dApost0 = -0.0084 mV
- weight bounds = [0, 0.8] mV

## Typical experiment protocol

1. Build network with deterministic seed.
2. Define memory subset(s) in excitatory population.
3. Training:
- apply elevated input to memory neurons,
- enable STDP during cue windows,
- disable STDP during rest windows.
4. Freeze STDP for clean evaluation.
5. Run recall with partial cue.
6. Compute metrics and save figures/JSON.

## Metrics you will see

- `recall_fraction`: fraction of memory neurons activated in recall window.
- `completion_fraction`: extra memory neurons recruited beyond cue.
- `non_memory_fraction`: off-target activation.
- Cross-memory contamination counts (overlap experiments).
- Mean targeted synaptic weights before/after interventions.

## Current results snapshot

The `results/` folder currently supports these broad conclusions:

- Baseline + STDP stability is good.
- Partial-cue recall works but completion can be modest depending on parameters.
- Overlap creates measurable interference.
- Targeted cell silencing causes strong targeted impairment.
- Synaptic depotentiation/reconsolidation disruption clearly weakens targeted weights, but behavioral recall drops are often small in current regimes.

Examples:
- `results/silencing/targeted_silencing_v1.json`: A recall drops from 0.515625 to 0.0 when A cells are silenced.
- `results/reconsolidation/reconsolidation_v2.json`: targeted weight mean drops from ~0.1815 to ~0.0635, with little recall change.
- `results/depotentiation/depotentiation_v5.json`: AA mean weight drops from ~0.1606 to ~0.0272 with minimal recall/completion change.

## Setup

### Requirements

- Python 3.10+ recommended
- Jupyter Notebook or JupyterLab
- brian2
- numpy
- scipy
- matplotlib
- pandas

### Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install brian2 numpy scipy matplotlib pandas jupyter
```

## How to run

Open notebooks in the listed order:

1. `notebooks/basic_network.ipynb`
2. `notebooks/add_stdp.ipynb`
3. `notebooks/single_memory_training.ipynb`
4. `notebooks/partial_cue_recall.ipynb`
5. `notebooks/overlapping_memories.ipynb`
6. `notebooks/overlap_recall.ipynb`
7. `notebooks/targeted_silencing.ipynb`
8. `notebooks/synaptic_depotentiation.ipynb`
9. `notebooks/reconsolidation_disruption.ipynb`

Tip:
- Keep seed values fixed when reproducing saved figures/results.
- Change one parameter family at a time when tuning.

## Reproducibility conventions

- Versioned JSON results (`*_v1.json`, `*_v2.json`, ...).
- Figures grouped by experiment in dedicated subfolders.
- Seeded network construction via `build_basic_network(..., seed_value=...)`.

## Known limitations

- Minimal single-compartment LIF abstraction.
- No explicit hippocampal subfield anatomy.
- Limited statistical sweeps across random seeds.
- Some synaptic interventions are strong at weight level but weak at behavior level, indicating compensation pathways.

## Suggested next development steps

- Add multi-seed evaluation and confidence intervals for recall metrics.
- Move repeated notebook helper code into `src/` utilities.
- Add structured parameter sweep scripts.
- Expand analysis module for standardized plots and report generation.
- Add context-dependent reconsolidation/extinction protocols.

## Documentation map

- Hypotheses: `notes/Hypotheses.md`
- Model design: `notes/Model_Design.md`
- Reading synthesis: `notes/Reading_Notes.md`
- Chronological log: `notes/Experimental_Log.md`
