"""
web/pages/03_telemetry.py — Live Telemetry Dashboard.

Two modes:
  Connected — reads live metrics from a running DAEG OMNIS API session
  Demo      — runs a local numpy simulation to show the dashboard live
"""

from __future__ import annotations

import time
import sys
import os
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Telemetry · DAEG OMNIS",
    page_icon="📡",
    layout="wide",
)

# ── Path setup for local demo ─────────────────────────────────────────────────
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from web.components.state_colors import STATE_COLOR, ALL_STATES
from web.components.metrics_cards import render_daeg_metrics

# ── Page header ───────────────────────────────────────────────────────────────
st.markdown("# 📡 Live Telemetry")
st.markdown("*Real-time cognitive metrics from an active DAEG OMNIS session.*")
st.divider()

# ── Mode selector ─────────────────────────────────────────────────────────────
mode = st.radio(
    "Source:",
    ["🧪 Demo (local simulation)", "🔌 Connected (API session)"],
    horizontal=True,
)
st.divider()

# ═══════════════════════════════════════════════════════════════════════════════
# CONNECTED MODE — read from live API
# ═══════════════════════════════════════════════════════════════════════════════
if mode == "🔌 Connected (API session)":
    st.markdown("### Connect to an active session")

    col1, col2 = st.columns(2)
    with col1:
        api_url = st.text_input(
            "API server URL",
            value="http://localhost:8000",
            placeholder="https://api.daeg-omnis.ai",
        )
        api_key = st.text_input("API key", type="password", placeholder="dt_... or dp_...")
    with col2:
        session_id = st.text_input("Session ID", placeholder="uuid returned by /session/start")
        refresh_ms = st.slider("Refresh interval (ms)", 200, 2000, 500, step=100)

    if st.button("▶ Start monitoring", type="primary"):
        if not (api_url and api_key and session_id):
            st.error("Provide API URL, key, and session ID.")
            st.stop()

        import requests

        status_box  = st.empty()
        metrics_box = st.empty()
        history_box = st.empty()

        history: list[dict] = []

        try:
            while True:
                try:
                    resp = requests.get(
                        f"{api_url}/health",
                        headers={"X-API-Key": api_key},
                        timeout=2,
                    )
                    data = resp.json()
                except Exception as e:
                    status_box.error(f"Connection error: {e}")
                    time.sleep(1)
                    continue

                status_box.success(
                    f"✓ Connected · {data.get('active_sessions', '?')} active sessions"
                )
                time.sleep(refresh_ms / 1000)

        except Exception:
            st.info("Monitoring stopped.")

# ═══════════════════════════════════════════════════════════════════════════════
# DEMO MODE — local numpy simulation
# ═══════════════════════════════════════════════════════════════════════════════
else:
    st.markdown("### Live simulation — DAEG OMNIS running locally")
    st.caption(
        "This demo runs the numpy DAEG engine on synthetic data. "
        "The metrics shown are identical to what a real training session produces."
    )

    # Config controls
    with st.expander("⚙️ Simulation config", expanded=False):
        col1, col2, col3 = st.columns(3)
        n_epochs  = col1.slider("Epochs", 5, 50, 20)
        noise_pct = col2.slider("Label noise %", 0, 60, 20, step=10)
        n_classes = col3.slider("Classes", 2, 10, 10)

    run_btn = st.button("▶ Run simulation", type="primary")

    if run_btn:
        # ── Setup ─────────────────────────────────────────────────────────────
        try:
            from daeg._engine import (
                DAEGPort, init_mlp, forward, backward,
                cross_entropy, compute_grad_norm,
            )
        except ImportError:
            st.error(
                "Could not import DAEG engine. "
                "Ensure the project root is in PYTHONPATH: "
                "`streamlit run web/app.py` from the `daeg-omnis/` directory."
            )
            st.stop()

        SEED  = 42; BATCH = 32; ARCH = [64, 128, 64, n_classes]
        rng   = np.random.default_rng(SEED)
        np.random.seed(SEED)

        X = rng.standard_normal((400, 64))
        y = rng.integers(0, n_classes, 400)

        # Inject noise
        flip_mask = rng.random(400) < (noise_pct / 100)
        for i in np.where(flip_mask)[0]:
            y[i] = rng.choice([c for c in range(n_classes) if c != y[i]])

        oh     = lambda yy: np.eye(n_classes)[yy]
        n_steps = len(X) // BATCH
        total   = n_epochs * n_steps

        cfg = {
            "meta_regulator": {"phi": 1.61803398875, "delta_max": 1.0, "eta": 0.5},
            "model_params":   {"vanishing_threshold": 1e-6, "mu": 0.9,
                               "lambda_conf": 0.7, "base_lr": 0.001},
            "rubber_params":  {"beta": 0.95, "lambda_rubber": 1.0},
            "phi_pi_params":  {"T_p": 100.0},
            "states":         {"theta_pride": 0.8, "theta_fool": 0.3, "epsilon_loss": 0.01},
            "memory_system":  {"m_0": 0.1, "tau_m": 100, "xi": 0.3, "t_0": 1.0},
            "training":       {"total_steps": total},
        }

        params = init_mlp(ARCH, seed=SEED)
        opt    = [{"vW": np.zeros_like(p["W"]), "vb": np.zeros_like(p["b"])}
                  for p in params]
        daeg   = DAEGPort(cfg)
        lr     = 0.001

        # ── UI placeholders ────────────────────────────────────────────────────
        progress      = st.progress(0)
        epoch_status  = st.empty()

        st.markdown("#### Live metrics")
        metrics_slot  = st.empty()

        col_l, col_r  = st.columns(2)
        loss_chart    = col_l.empty()
        lambda_chart  = col_r.empty()

        col3, col4    = st.columns(2)
        step_chart    = col3.empty()
        state_chart   = col4.empty()

        history: list[dict] = []

        # ── Training loop ──────────────────────────────────────────────────────
        for ep in range(n_epochs):
            idx   = rng.permutation(len(X))
            Xe    = X[idx]; Ye = oh(y[idx])
            ep_losses: list[float] = []

            for b in range(n_steps):
                xb = Xe[b*BATCH:(b+1)*BATCH]
                ob = Ye[b*BATCH:(b+1)*BATCH]
                probs, cache = forward(params, xb)
                loss  = cross_entropy(probs, ob)
                grads = backward(params, cache, ob)
                gn    = compute_grad_norm(grads)

                if not (np.isfinite(loss) and np.isfinite(gn)):
                    continue

                rhythm = (ep * n_steps + b + 1) / total
                for i, (p, g, s) in enumerate(zip(params, grads, opt)):
                    dW = daeg.modulate(g["dW"].ravel(), probs, loss, rhythm,
                                       f"W_{i}").reshape(g["dW"].shape)
                    db = daeg.modulate(g["db"].ravel(), probs, loss, rhythm,
                                       f"b_{i}").reshape(g["db"].shape)
                    s["vW"] = 0.9 * s["vW"] + dW
                    s["vb"] = 0.9 * s["vb"] + db
                    p["W"] -= lr * s["vW"]
                    p["b"] -= lr * s["vb"]
                ep_losses.append(loss)

            mean_loss = float(np.mean(ep_losses)) if ep_losses else 0.0
            row = {
                "Epoch":         ep + 1,
                "Loss":          round(mean_loss, 5),
                "State":         daeg.current_state,
                "auto_lambda":   round(float(daeg.auto_lambda), 4),
                "gamma_step":    round(float(daeg.gamma_step), 4),
                "balance_factor": round(float(daeg.balance_factor), 4),
            }
            history.append(row)
            df = pd.DataFrame(history)

            # Update UI
            progress.progress((ep + 1) / n_epochs)
            epoch_status.markdown(
                f"**Epoch {ep+1}/{n_epochs}** · "
                f"Loss `{row['Loss']:.4f}` · "
                f"State **{row['State']}**"
            )

            with metrics_slot.container():
                render_daeg_metrics(
                    state=row["State"],
                    auto_lambda=row["auto_lambda"],
                    gamma_step=row["gamma_step"],
                    balance_factor=row["balance_factor"],
                    warmup_active=(daeg.global_step <= daeg.warmup_steps),
                )

            loss_chart.line_chart(
                df.set_index("Epoch")[["Loss"]],
                use_container_width=True,
                height=200,
            )
            lambda_chart.line_chart(
                df.set_index("Epoch")[["auto_lambda"]],
                use_container_width=True,
                height=200,
            )
            step_chart.line_chart(
                df.set_index("Epoch")[["gamma_step"]],
                use_container_width=True,
                height=200,
            )

            # State index chart
            state_order = {s: i for i, s in enumerate(ALL_STATES)}
            df["state_idx"] = df["State"].map(state_order)
            state_chart.line_chart(
                df.set_index("Epoch")[["state_idx"]],
                use_container_width=True,
                height=200,
            )

        # ── Final summary ──────────────────────────────────────────────────────
        st.success(f"Simulation complete — {n_epochs} epochs, noise={noise_pct}%")

        st.markdown("#### State distribution")
        state_counts = df["State"].value_counts().reset_index()
        state_counts.columns = ["State", "Count"]
        cols_sc = st.columns(min(len(state_counts), 5))
        for i, row_ in state_counts.iterrows():
            s     = row_["State"]
            color = STATE_COLOR.get(s, "#888")
            with cols_sc[i % 5]:
                st.markdown(
                    f"<div style='background:{color}18; border:1px solid {color}50; "
                    f"border-radius:6px; padding:8px; text-align:center;'>"
                    f"<p style='color:{color}; font-weight:700; margin:0;'>{s}</p>"
                    f"<p style='color:#aaa; margin:2px 0 0; font-size:1.1rem;'>"
                    f"{row_['Count']}</p></div>",
                    unsafe_allow_html=True,
                )

        with st.expander("Full epoch log"):
            st.dataframe(df, use_container_width=True)
