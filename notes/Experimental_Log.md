Base network v3 accepted.
Observed:
- Excitatory raster is much less synchronized than the initial baseline.
- Inhibitory activity is sparse but active.
- Population firing rates are irregular and moderate.
- Voltage traces confirm stable threshold-reset spiking.

Interpretation:
This version is stable enough to use as the baseline network for adding EE plasticity.

STDP run v1 accepted.
Observed:
- Base network remained stable after adding EE plasticity.
- Sample EE synaptic weights changed over time.
- Some synapses potentiated while others remained nearly unchanged.
- Final EE weight distribution broadened around the initial range.

Interpretation:
STDP is functioning correctly and the network remains stable under plastic EE synapses.

Single memory training v3 accepted.
Observed:
- One excitatory subset was repeatedly stimulated as memory A.
- STDP was enabled during cue periods and disabled during rest periods.
- Outside-memory EE weights remained mostly stable.
- Within-memory EE synapses showed stronger changes than outside-memory synapses.
- Some within-memory synapses potentiated strongly, while others depressed, causing the mean within-memory weight to decrease overall.

Interpretation:
Learning is now more selective and cue-focused than in earlier runs, even though net within-memory potentiation is not uniform across all trained synapses.

Next step:
Test partial cue recall by presenting only a subset of memory A neurons after training and measuring reactivation of the trained pattern.