"""
web/components/metrics_cards.py — Reusable metric display components.
"""

import streamlit as st
from web.components.state_colors import STATE_COLOR, STATE_DESC, STATE_MULT


def render_state_badge(state: str) -> None:
    """Render a coloured state badge inline."""
    color = STATE_COLOR.get(state, "#888")
    st.markdown(
        f"<span style='background:{color}20; color:{color}; "
        f"border:1px solid {color}60; padding:3px 12px; "
        f"border-radius:20px; font-weight:600; font-size:0.85rem; "
        f"letter-spacing:0.05em;'>{state}</span>",
        unsafe_allow_html=True,
    )


def render_daeg_metrics(
    state: str,
    auto_lambda: float,
    gamma_step: float,
    balance_factor: float,
    warmup_active: bool = False,
) -> None:
    """
    Four-column metric card row: state, auto_lambda, gamma_step, balance.
    Call after every training step to update the live dashboard.
    """
    col1, col2, col3, col4 = st.columns(4)

    color = STATE_COLOR.get(state, "#888")
    mult  = STATE_MULT.get(state, 1.0)

    with col1:
        st.markdown(
            f"<div style='background:{color}15; border:1px solid {color}40; "
            f"border-radius:8px; padding:12px 16px;'>"
            f"<p style='margin:0; font-size:0.75rem; color:#888;'>COGNITIVE STATE</p>"
            f"<p style='margin:4px 0 0; font-size:1.3rem; font-weight:700; color:{color};'>"
            f"{state}</p>"
            f"<p style='margin:2px 0 0; font-size:0.7rem; color:#666;'>"
            f"×{mult} gradient · {'⚡ warmup' if warmup_active else ''}</p>"
            f"</div>",
            unsafe_allow_html=True,
        )

    with col2:
        phi_sq = 1.618 ** 2
        pct    = min(100, int((auto_lambda - 1.0) / (phi_sq - 1.0) * 100))
        st.metric(
            label="auto_lambda λ",
            value=f"{auto_lambda:.4f}",
            help=f"Rubber damping strength ∈ [1.0, φ²={phi_sq:.3f}]. "
                 f"Higher = more anomaly damping.",
        )
        st.progress(pct / 100, text=f"{pct}% of φ² ceiling")

    with col3:
        st.metric(
            label="gamma_step γ",
            value=f"{gamma_step:.4f}",
            delta=f"{'η damped' if gamma_step < 0.95 else 'η stable'}",
            delta_color="inverse" if gamma_step < 0.95 else "normal",
            help="η-transition damping coefficient ∈ [0,1]. "
                 "Drops when MetaTuner fires a discrete jump.",
        )
        st.progress(gamma_step, text=f"{gamma_step*100:.1f}% η retained")

    with col4:
        phi_inv = 0.618
        pct_b   = min(100, int(balance_factor / phi_inv * 100))
        st.metric(
            label="balance_factor",
            value=f"{balance_factor:.4f}",
            help=f"Living memory / confidence balance ∈ [0, φ⁻¹={phi_inv:.3f}]. "
                 f"R1 hard cap at φ⁻¹.",
        )
        st.progress(pct_b / 100, text=f"{pct_b}% of φ⁻¹ cap")
