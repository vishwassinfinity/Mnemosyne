from brian2 import *
import numpy as np


def get_params(scale: int = 1000) -> dict:
    if scale <= 0:
        raise ValueError("scale must be a positive integer")

    Ne = int(0.8 * scale)
    Ni = scale - Ne

    return {
        "N": scale,
        "Ne": Ne,
        "Ni": Ni,
        "tau": 20 * ms,
        "v_rest": -65 * mV,
        "v_reset": -65 * mV,
        "v_thresh": -50 * mV,
        "refractory": 5 * ms,
        "input_drive_E": 14 * mV,
        "input_drive_I": 12 * mV,
        "p_ee": 0.015,
        "p_ei": 0.02,
        "p_ie": 0.02,
        "p_ii": 0.02,
        "w_ee": 0.32 * mV,
        "w_ei": 0.35 * mV,
        "w_ie": -1.25 * mV,
        "w_ii": -1.0 * mV,
    }


def build_basic_network(scale: int = 1000, seed_value: int = 42, use_plastic_ee: bool = False):
    start_scope()
    seed(seed_value)
    np.random.seed(seed_value)

    params = get_params(scale)

    eqs = """
    dv/dt = (v_rest - v + I_input) / tau : volt (unless refractory)
    I_input : volt
    v_rest : volt
    v_reset : volt
    v_thresh : volt
    tau : second
    """

    E = NeuronGroup(
        params["Ne"],
        eqs,
        threshold="v > v_thresh",
        reset="v = v_reset",
        refractory=params["refractory"],
        method="euler",
    )

    Inh = NeuronGroup(
        params["Ni"],
        eqs,
        threshold="v > v_thresh",
        reset="v = v_reset",
        refractory=params["refractory"],
        method="euler",
    )

    E.v = params["v_rest"] + np.random.randn(params["Ne"]) * 2 * mV
    Inh.v = params["v_rest"] + np.random.randn(params["Ni"]) * 2 * mV

    E.v_rest = params["v_rest"]
    Inh.v_rest = params["v_rest"]

    E.v_reset = params["v_reset"]
    Inh.v_reset = params["v_reset"]

    E.v_thresh = params["v_thresh"]
    Inh.v_thresh = params["v_thresh"]

    E.tau = params["tau"]
    Inh.tau = params["tau"]

    E.I_input = params["input_drive_E"] + np.random.randn(params["Ne"]) * 2.0 * mV
    Inh.I_input = params["input_drive_I"] + np.random.randn(params["Ni"]) * 2.0 * mV

    if not use_plastic_ee:
        S_EE = Synapses(E, E, on_pre="v_post += w", namespace={"w": params["w_ee"]})
        S_EE.connect(condition="i != j", p=params["p_ee"])
    else:
        S_EE = None

    S_EI = Synapses(E, Inh, on_pre="v_post += w", namespace={"w": params["w_ei"]})
    S_EI.connect(p=params["p_ei"])

    S_IE = Synapses(Inh, E, on_pre="v_post += w", namespace={"w": params["w_ie"]})
    S_IE.connect(p=params["p_ie"])

    S_II = Synapses(Inh, Inh, on_pre="v_post += w", namespace={"w": params["w_ii"]})
    S_II.connect(condition="i != j", p=params["p_ii"])

    spike_E = SpikeMonitor(E)
    spike_I = SpikeMonitor(Inh)

    rate_E = PopulationRateMonitor(E)
    rate_I = PopulationRateMonitor(Inh)

    state_E = StateMonitor(E, "v", record=range(min(10, params["Ne"])))
    state_I = StateMonitor(Inh, "v", record=range(min(5, params["Ni"])))

    net_objects = [
    E, Inh,
    S_EI, S_IE, S_II,
    spike_E, spike_I,
    rate_E, rate_I,
    state_E, state_I
    ]

    if S_EE is not None:
        net_objects.insert(2, S_EE)

    net = Network(*net_objects)

    return {
        "params": params,
        "E": E,
        "I": Inh,
        "S_EE": S_EE,
        "S_EI": S_EI,
        "S_IE": S_IE,
        "S_II": S_II,
        "spike_E": spike_E,
        "spike_I": spike_I,
        "rate_E": rate_E,
        "rate_I": rate_I,
        "state_E": state_E,
        "state_I": state_I,
        "net": net,
    }