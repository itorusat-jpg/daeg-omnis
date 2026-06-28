"""
web/pages/01_philosophy.py — DAEG OMNIS Philosophy page.
Explains the bio-mimetic framework and core concepts.
"""

import streamlit as st

st.set_page_config(page_title="Philosophy · DAEG OMNIS", page_icon="🌿", layout="wide")

st.markdown("# 🌿 The Bio-Mimetic Framework")
st.markdown(
    "*Why neural networks should learn the way living systems do.*"
)
st.divider()

# ── Hero concept ──────────────────────────────────────────────────────────────
col_text, col_eq = st.columns([3, 2])

with col_text:
    st.markdown("""
### The Problem with Standard Optimizers

Every standard optimizer — SGD, Adam, AdamW — treats each training step
identically. The learning rate is a fixed number. The gradient is scaled,
clipped, and applied. There is no concept of **cognitive state**, no memory
of past experience, no rhythm to the learning process.

Biological neural systems do not work this way.

The brain modulates signal propagation based on context, confidence, and
accumulated experience. It slows down when uncertain. It accelerates when
a pattern is clear. It protects consolidated knowledge from disruption.

**DAEG OMNIS** brings these principles into gradient optimization.
""")

with col_eq:
    st.markdown("##### The φ-Π Engine")
    st.markdown(r"""
The core modulation operator applies two complementary forces to every gradient:

$$\Phi\Pi(g, t) = \underbrace{(g + g/\varphi)}_{\text{spatial recursion}} + \underbrace{(g + g \cdot e^{i2\pi t/T_p})}_{\text{temporal oscillation}}$$

The **spatial** term encodes the Golden Ratio's self-similar structure —
each gradient is related to its own φ-scaled version.

The **temporal** term introduces rhythm — the oscillation period $T_p$
creates a pulse that periodically amplifies and attenuates updates.
""")

st.divider()

# ── Three pillars ─────────────────────────────────────────────────────────────
st.markdown("## Three Pillars")

p1, p2, p3 = st.columns(3)

with p1:
    st.markdown("### 🔄 Rhythm")
    st.markdown("""
Learning is not linear — it is **rhythmic**.

The φ-oscillator generates a Cantor-set spectrum of frequencies.
The dominant frequency at each step determines the cognitive state.
The state determines how intensely the network should learn right now.

*High resonance → CURIOUS or SURPRISE → accelerated adaptation.*
*Low resonance → FOOL or OVER → braking and consolidation.*
""")

with p2:
    st.markdown("### 🧠 Memory")
    st.markdown(r"""
Experience shapes future learning.

The **Living Memory** volume grows by powers of φ every $\tau_M$ steps:

$$|M_t^L| = M_0 \cdot \varphi^{\lfloor t / \tau_M \rfloor}$$

Memory couples with confidence to produce a self-regulating feedback:
when the model is uncertain, memory influence grows; when confident,
it recedes. The balance is capped at φ⁻¹ to prevent runaway amplification.
""")

with p3:
    st.markdown("### 🛡️ Adaptation")
    st.markdown("""
The system adapts to its own behaviour.

**Auto-Rubber** monitors gradient norm anomalies relative to the
system's own rolling baseline — not absolute thresholds. Only genuine
spikes trigger strong damping.

**Fisher Protection** (Premium) identifies which parameters encode
consolidated knowledge and shields them when the system encounters
new tasks — preventing catastrophic forgetting without a separate loss term.
""")

st.divider()

# ── Cognitive states visual ────────────────────────────────────────────────────
st.markdown("## The 10-State Cognitive Cycle")

from web.components.state_colors import STATE_COLOR, STATE_DESC, STATE_MULT

cols = st.columns(5)
states_ordered = [
    ("LEARN", "CONF", "PRIDE", "CURIOUS", "SURPRISE"),
    ("INIT", "BALANCE", "OVER", "UNCERT", "FOOL"),
]
for row_idx, row in enumerate(states_ordered):
    for col_idx, state in enumerate(row):
        color = STATE_COLOR[state]
        mult  = STATE_MULT[state]
        desc  = STATE_DESC[state]
        with cols[col_idx]:
            st.markdown(
                f"<div style='background:{color}18; border:1px solid {color}50; "
                f"border-radius:8px; padding:10px 12px; margin-bottom:8px;'>"
                f"<p style='margin:0; font-weight:700; color:{color}; font-size:0.9rem;'>"
                f"{state}</p>"
                f"<p style='margin:2px 0; font-size:0.7rem; color:#aaa;'>×{mult} gradient</p>"
                f"<p style='margin:0; font-size:0.68rem; color:#777;'>{desc.split('—')[0].strip()}</p>"
                f"</div>",
                unsafe_allow_html=True,
            )

st.divider()

# ── Why not Adam ──────────────────────────────────────────────────────────────
st.markdown("## DAEG OMNIS vs Standard Optimizers")

comparison_data = {
    "Capability": [
        "Gradient stability (std)",
        "Noise resistance (60% labels)",
        "Cognitive state diagnostics",
        "Noise level sensing",
        "Continual learning protection",
        "Autonomous hyper-parameter tuning",
        "Interpretable training signal",
    ],
    "SGD": ["Medium", "Poor", "✗", "✗", "✗", "✗", "✗"],
    "Adam / AdamW": ["Medium", "Medium", "✗", "✗", "✗", "✗", "✗"],
    "DAEG OMNIS": [
        "40× lower std ✓",
        "+0.83pp accuracy ✓",
        "10 states ✓",
        "Via state freq ✓",
        "Fisher (Premium) ✓",
        "MetaTuner (Premium) ✓",
        "Full pipeline ✓",
    ],
}

import pandas as pd
st.dataframe(
    pd.DataFrame(comparison_data).set_index("Capability"),
    use_container_width=True,
    height=280,
)

st.divider()
st.markdown(
    "<p style='text-align:center; color:#555;'>"
    "Continue to <b>Benchmarks</b> to see the validated numerical results →"
    "</p>",
    unsafe_allow_html=True,
)
