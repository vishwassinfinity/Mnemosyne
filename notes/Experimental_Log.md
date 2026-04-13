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

Overlapping memories v1:
Observed:
- Defined memory A and memory B with controlled partial overlap.
- Memory A size: 64, memory B size: 64, shared neurons: 19.
- Trained memory A and memory B sequentially using cue-focused STDP.
- Training raster showed distinct A-only, B-only, and shared neuron populations.
- Mean EE weights after training were not equal across groups: BB was strongest, AA was weaker, and outside weights remained relatively high.

Interpretation:
The network now contains two overlapping memory populations, but sequential training introduced interference. Memory B appears to have strengthened more than memory A, suggesting that the second memory may partially overwrite or compete with the first.

Overlapping memory recall v1:
Observed:
- Trained overlapping memories A and B with controlled shared neurons.
- Tested partial cue recall for memory A and memory B separately after freezing STDP.
- Measured recall fraction, completion fraction, and non-memory activation for both memories.
- Compared recall strength and interference between A and B.

Interpretation:
This stage reveals whether overlapping memories remain distinguishable after sequential training and how much interference arises from shared neurons and overlapping connectivity.

Targeted silencing v1:
Observed:
- Silenced memory A neurons during recall in the overlapping-memory setting.
- Memory A baseline recall was about 0.51 and dropped to nearly zero after silencing.
- Memory B baseline recall was about 0.50 and dropped to about 0.36 when memory A was silenced.
- The target-memory recall drop was much larger than the non-target-memory recall drop.

Interpretation:
Cell-level silencing effectively disrupted the intended target memory while also causing a smaller off-target impairment in the overlapping non-target memory. This off-target effect is consistent with shared neurons between memories A and B.

Synaptic Depotentiation of Overlapping Memories:
Observed:
- Targeted depotentiation successfully reduced the mean recurrent AA synaptic weight.
- Baseline and post-depotentiation recall rasters for memory A looked very similar overall.
- Memory B recall also remained largely unchanged after depotentiating memory A-related synapses.
- Completion and recall comparison plots showed only a very small or negligible drop.

Interpretation:
The depotentiation mechanism is working at the synaptic level because the targeted weights were clearly weakened. However, under the current parameter setting, this weakening is not strong enough to produce a clear behavioral recall deficit. The network is still able to support recall through remaining recurrent connections, overlap structure, or cue-driven activity.

Reconsolidation Disruption of Overlapping Memories v2:

Observed:
-Targeted reconsolidation disruption successfully reduced the mean strength of the selected synapses.
-The targeted weight comparison plot showed a clear drop after disruption.
-Baseline and post-disruption recall for memory A looked almost identical overall.
-Memory B recall also remained essentially unchanged after disrupting memory A-related completion pathways.
-Recall comparison and drop plots showed little to no measurable behavioral effect.

Interpretation:
The reconsolidation disruption is working at the synaptic level because the selected pathway weights were clearly weakened. However, under the current parameter setting, this disruption is still not strong enough to impair recall in a visible way. The network is likely compensating through alternate recurrent routes, overlap structure, or direct cue support, allowing both memories to remain stable despite the targeted weakening.

Next step:
Proceed to the next experiment in the pipeline, and revisit reconsolidation disruption later for tuning if a stronger or more selective recall deficit is needed