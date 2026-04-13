from brian2 import *


def get_stdp_params() -> dict:
    return {
        "taupre": 20 * ms,
        "taupost": 20 * ms,
        "dApre0": 0.008 * mV,
        "dApost0": -0.0084 * mV,
        "wmax": 0.8 * mV,
        "w_init_expr": "0.18*mV + rand()*0.05*mV",
    }


def create_ee_stdp_synapses(E, params: dict, stdp_params: dict | None = None):
    if stdp_params is None:
        stdp_params = get_stdp_params()

    S_EE = Synapses(
        E,
        E,
        """
        w : volt
        dApre/dt = -Apre / taupre : volt (event-driven)
        dApost/dt = -Apost / taupost : volt (event-driven)
        taupre : second (shared)
        taupost : second (shared)
        dApre0 : volt (shared)
        dApost0 : volt (shared)
        wmax : volt (shared)
        """,
        on_pre="""
        v_post += w
        Apre += dApre0
        w = clip(w + Apost, 0*mV, wmax)
        """,
        on_post="""
        Apost += dApost0
        w = clip(w + Apre, 0*mV, wmax)
        """,
    )

    S_EE.connect(condition="i != j", p=params["p_ee"])

    S_EE.taupre = stdp_params["taupre"]
    S_EE.taupost = stdp_params["taupost"]
    S_EE.dApre0 = stdp_params["dApre0"]
    S_EE.dApost0 = stdp_params["dApost0"]
    S_EE.wmax = stdp_params["wmax"]

    S_EE.w = stdp_params["w_init_expr"]

    return S_EE