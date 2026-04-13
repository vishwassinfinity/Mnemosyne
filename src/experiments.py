from brian2 import *

start_scope()

N = 100
eqs = '''
dv/dt = (v_rest - v) / tau : volt
v_rest : volt
tau : second
'''

G = NeuronGroup(
    N,
    eqs,
    threshold='v > -50*mV',
    reset='v = -65*mV',
    method='euler'
)

G.v = -65*mV
G.v_rest = -65*mV
G.tau = 20*ms

eqs = '''
dv/dt = (v_rest - v + I) / tau : volt
I : volt
v_rest : volt
tau : second
'''


spikes = SpikeMonitor(G)
voltages = StateMonitor(G, 'v', record=[0, 1, 2, 3, 4])
rates = PopulationRateMonitor(G)

run(500*ms)

Ne = 800
Ni = 200

E = NeuronGroup(Ne, eqs, threshold='v > -50*mV', reset='v = -65*mV', method='euler')
I = NeuronGroup(Ni, eqs, threshold='v > -50*mV', reset='v = -65*mV', method='euler')