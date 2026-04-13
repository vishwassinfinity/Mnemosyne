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

Partial cue recall v2 accepted.
Observed:
- Trained memory A and froze STDP before recall testing.
- Presented a partial cue containing 32 of 64 memory A neurons.
- Recalled memory A neurons: 33.
- Active non-memory neurons: 25.
- Recall selectivity improved compared with the earlier recall run.

Interpretation:
The network now shows more selective recall, with memory A reactivation exceeding non-memory activation. However, pattern completion remains modest because the recalled memory A size is only slightly larger than the partial cue itself.

Next step:
Train overlapping memories A and B with partial overlap, then compare recall and interference between them.