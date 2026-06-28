"""
web/pages/04_portal.py — DAEG OMNIS User Portal.
API key management, usage statistics, tier comparison, and upgrade CTA.
"""

from __future__ import annotations

import requests
import streamlit as st

st.set_page_config(
    page_title="Portal · DAEG OMNIS",
    page_icon="🔑",
    layout="wide",
)

st.markdown("# 🔑 User Portal")
st.markdown("*Manage your API keys and monitor usage.*")
st.divider()

# ── Config ────────────────────────────────────────────────────────────────────
# Set your deployment URL here
DEFAULT_API_URL = "https://your-deployment-url"

# ── Server connection ─────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### API Server")
    api_url = st.text_input(
        "Server URL",
        value=DEFAULT_API_URL,
        key="portal_api_url",
    )
    st.divider()
    st.caption("The portal connects to a running DAEG OMNIS API server.")

# ── Tab layout ────────────────────────────────────────────────────────────────
tab_get, tab_check, tab_tiers, tab_quick = st.tabs([
    "🆕 Get API Key",
    "🔍 Check Key Status",
    "📋 Tier Comparison",
    "⚡ Quick Start",
])

# ──────────────────────────────────────────────────────────────────────────────
# Tab 1: Get API Key
# ──────────────────────────────────────────────────────────────────────────────
with tab_get:
    st.markdown("### Generate a new API key")

    col1, col2 = st.columns([2, 1])
    with col1:
        email = st.text_input("Email address", placeholder="you@example.com")
        tier  = st.selectbox("Access tier", ["trial", "premium"])

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        if tier == "trial":
            st.info("**Trial:** 1,000 calls/day · Models ≤1M params · Basic pipeline")
        else:
            st.success("**Premium:** Unlimited · Full pipeline · Compiled binary")

    if st.button("Generate key", type="primary"):
        if not email:
            st.error("Email is required.")
        else:
            try:
                resp = requests.post(
                    f"{api_url}/auth/keys",
                    json={"email": email, "tier": tier},
                    timeout=5,
                )
                if resp.status_code == 200:
                    data = resp.json()
                    st.success("✅ API key generated successfully!")
                    st.code(data["api_key"], language=None)
                    st.warning(
                        "⚠️ **Copy this key now.** It will not be shown again. "
                        "Store it securely."
                    )
                    col_a, col_b, col_c = st.columns(3)
                    col_a.metric("Tier", data["tier"].upper())
                    col_b.metric(
                        "Daily limit",
                        str(data.get("daily_limit", "∞")),
                    )
                    col_c.metric("Status", "Active")
                else:
                    st.error(f"Server error: {resp.status_code} — {resp.text}")
            except requests.ConnectionError:
                st.error(
                    f"Could not connect to {api_url}. "
                    "Is the DAEG OMNIS API server running?"
                )
            except Exception as e:
                st.error(f"Unexpected error: {e}")

# ──────────────────────────────────────────────────────────────────────────────
# Tab 2: Check Key Status
# ──────────────────────────────────────────────────────────────────────────────
with tab_check:
    st.markdown("### Check key validity and usage")

    api_key_input = st.text_input(
        "API key",
        type="password",
        placeholder="dt_... or dp_...",
        key="check_key_input",
    )

    if st.button("Check status", type="primary"):
        if not api_key_input:
            st.error("Provide an API key.")
        else:
            try:
                resp = requests.get(
                    f"{api_url}/auth/keys/status",
                    headers={"X-API-Key": api_key_input},
                    timeout=5,
                )
                if resp.status_code == 200:
                    data = resp.json()
                    st.success("✅ Key is valid and active")

                    c1, c2, c3, c4 = st.columns(4)
                    c1.metric("Tier", data["tier"].upper())
                    c2.metric("Calls today", data["calls_today"])
                    limit = data.get("daily_limit")
                    c3.metric("Daily limit", str(limit) if limit else "∞ (Premium)")
                    if limit:
                        used_pct = round(data["calls_today"] / limit * 100, 1)
                        c4.metric("Usage", f"{used_pct}%")
                        st.progress(
                            min(1.0, data["calls_today"] / limit),
                            text=f"{data['calls_today']} / {limit} calls today",
                        )
                    else:
                        c4.metric("Usage", "Unlimited")

                    if data["tier"] == "trial":
                        remaining = (limit or 1000) - data["calls_today"]
                        if remaining < 100:
                            st.warning(
                                f"⚠️ Only {remaining} calls remaining today. "
                                "Consider upgrading to Premium for unlimited access."
                            )

                elif resp.status_code == 401:
                    st.error("Invalid API key.")
                elif resp.status_code == 403:
                    st.error("Key is expired or deactivated.")
                else:
                    st.error(f"Error {resp.status_code}: {resp.text}")

            except requests.ConnectionError:
                st.error(f"Could not connect to {api_url}.")
            except Exception as e:
                st.error(f"Unexpected error: {e}")

# ──────────────────────────────────────────────────────────────────────────────
# Tab 3: Tier Comparison
# ──────────────────────────────────────────────────────────────────────────────
with tab_tiers:
    st.markdown("### Access tier comparison")

    import pandas as pd
    tiers = pd.DataFrame({
        "Feature": [
            "Φ-Π Engine (rhythmic modulation)",
            "10-State Cognitive Machine",
            "Auto-Rubber v3 (anomaly damping)",
            "γ_step η-transition damping",
            "Meta-Auto-Tuner (lr/η/T_p adaptation)",
            "Fisher-Weighted Protection",
            "Continual learning boundary detection",
            "Model size limit",
            "Daily call limit",
            "Execution mode",
            "Latency per step",
            "Observable metrics (state, λ, γ)",
        ],
        "Trial": [
            "✅", "✅", "✅",
            "✗", "✗", "✗", "✗",
            "≤ 1M parameters",
            "1,000 / day",
            "Remote (HTTP)",
            "~20–50ms",
            "✅",
        ],
        "Premium": [
            "✅", "✅", "✅",
            "✅", "✅", "✅", "✅",
            "≤ 500M parameters",
            "Unlimited",
            "Local (compiled binary)",
            "~0ms (in-process)",
            "✅",
        ],
    })
    st.dataframe(tiers.set_index("Feature"), use_container_width=True, height=450)

    st.divider()
    col_t, col_p = st.columns(2)
    with col_t:
        st.markdown("""
**Trial — best for:**
- Exploring DAEG OMNIS with small models
- Testing integration with your training loop
- Research experiments ≤1M param networks
- Evaluating the bio-mimetic framework
        """)
    with col_p:
        st.markdown("""
**Premium — best for:**
- Production training (ResNet, Transformer scale)
- Zero-latency gradient modulation
- Continual/lifelong learning pipelines
- Full MetaTuner autonomous adaptation
- Enterprise IP protection (compiled binary)
        """)

# ──────────────────────────────────────────────────────────────────────────────
# Tab 4: Quick Start
# ──────────────────────────────────────────────────────────────────────────────
with tab_quick:
    st.markdown("### Integration guide")

    install_tab, remote_tab, local_tab, fisher_tab = st.tabs([
        "Install", "Remote (Trial)", "Local (Premium)", "Continual Learning"
    ])

    with install_tab:
        st.code("""
# Install client library
pip install daeg-client

# Premium only: install compiled binary (link from your Premium portal)
pip install daeg-core-compiled
        """, language="bash")

    with remote_tab:
        st.code("""
import torch
import torch.nn as nn
from daeg_client import DAEGOptimizer

model     = nn.Sequential(nn.Linear(784, 256), nn.ReLU(), nn.Linear(256, 10))
criterion = nn.CrossEntropyLoss()

optimizer = DAEGOptimizer(
    model.parameters(),
    api_key="dt_your_trial_key",
    server_url="https://your-deployment-url",  # Set your deployment URL here
    mode="remote",
    total_steps=n_epochs * steps_per_epoch,
)

for epoch in range(n_epochs):
    for X_batch, y_batch in dataloader:
        optimizer.zero_grad()
        out   = model(X_batch)
        probs = torch.softmax(out.detach(), dim=-1)
        loss  = criterion(out, y_batch)
        loss.backward()
        optimizer.step(probs=probs.mean(dim=0), loss=loss.item())

        # Live DAEG metrics — available after every step
        print(f"State: {optimizer.cognitive_state}")
        print(f"λ_auto: {optimizer.auto_lambda:.4f}")
        print(f"γ_step: {optimizer.gamma_step:.4f}")

optimizer.close()  # flush telemetry, release session
        """, language="python")

    with local_tab:
        st.code("""
from daeg_client import DAEGOptimizer

# mode='local' uses compiled binary — zero HTTP latency per step
# API contacted only for key validation + telemetry sync every 50 steps
optimizer = DAEGOptimizer(
    model.parameters(),
    api_key="dp_your_premium_key",
    server_url="https://your-deployment-url",  # Set your deployment URL here
    mode="local",               # or mode="auto" — auto-selects by model size
    total_steps=n_epochs * steps_per_epoch,
    daeg_config={
        "lambda_rubber": 1.0,   # rubber base strength
        "tau_m": 100.0,         # memory growth period (steps)
        "eta": 0.5,             # meta-regulator sensitivity
        "T_p": 100.0,           # phi-pi operator period
    },
    telemetry_sync_every=50,    # push metrics to Observatory every 50 steps
)

# Training loop identical to Trial mode — the mode is transparent
for epoch in range(n_epochs):
    for X_batch, y_batch in dataloader:
        optimizer.zero_grad()
        loss = criterion(model(X_batch), y_batch)
        loss.backward()
        optimizer.step(probs=..., loss=loss.item())

optimizer.close()
        """, language="python")

    with fisher_tab:
        st.code("""
# Continual Learning: Task A → Task B
# Requires local mode (Premium)

# ── Task A training ────────────────────────────────────────────────────────
for X_batch, y_batch in task_a_loader:
    optimizer.zero_grad()
    loss = criterion(model(X_batch), y_batch)
    loss.backward()
    optimizer.step(probs=..., loss=loss.item())
    optimizer.accumulate_fisher()   # accumulate per-param Fisher info

# Finalise after Task A — snapshots θ_A, activates forgetting protection
optimizer.finalise_task()

# ── Task B training — catastrophic forgetting automatically mitigated ───────
for X_batch, y_batch in task_b_loader:
    optimizer.zero_grad()
    loss = criterion(model(X_batch), y_batch)
    loss.backward()
    optimizer.step(probs=..., loss=loss.item())
    # Fisher elastic pull active: Δg += φ⁻¹ · F_i · (θ − θ_A)
    # Critical Task-A params: λ scaled up to φ² ≈ 2.62 (strong protection)
    # Unimportant params: λ unchanged (no overhead)

optimizer.close()
        """, language="python")
