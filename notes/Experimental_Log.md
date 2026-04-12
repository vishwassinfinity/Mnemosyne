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

Next step:
Begin single memory training by repeatedly stimulating one cue-defined excitatory subset.