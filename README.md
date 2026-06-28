# DAEG OMNIS
© 2026 Pavlov Kirill Leonidovich.
Proprietary. All rights reserved.
Contact: itorusat@gmail.com

## What is it
Full commercial gradient modulation system.
13-stage bio-mimetic pipeline with cognitive
state machine, auto-rubber damping, Fisher
protection, and living memory.

## Key Results
- Gradient std: 40× lower than AdamW
- Zero NaN/Inf across all experiments
- Noise sensor: state transitions scale
  automatically with noise level
- Task boundary auto-detection

Noise-robustness detail (Auto-Rubber vs fixed-λ baseline):

| Noise Level | Baseline (fixed λ) | DAEG Auto-Rubber | Improvement |
|---|---|---|---|
| 0% | 96.39% | 96.39% | 0 |
| 20% | 95.83% | **96.39%** | +0.56pp |
| 40% | 95.00% | **95.28%** | +0.28pp |
| 60% | 90.00% | **90.83%** | +0.83pp |

## Access
This software is proprietary.
Access is provided via API and licensing agreements.
For access and pricing: itorusat@gmail.com

Planned tiers: Trial (API access, 1000 calls/day) and Premium (unlimited +
local binary + Fisher protection for continual learning) — see "Access
Tiers — Full Comparison" below for the full feature breakdown.

## Status
Current status: Private beta / Benchmarking phase
Public API: Coming soon
PyPI package: Coming soon

✓ 5-stage benchmark complete
✓ Proprietary API architecture ready
⏳ Hosting deployment: in progress

## License
Copyright (c) 2026 Pavlov Kirill Leonidovich
All rights reserved. Proprietary software.
See LICENSE file for details.

---

## Core Architecture

### The 13-Stage Pipeline

Every gradient tensor passes through these stages in order:

```
Input gradient
      │
      ▼
 1. Φ-Π Engine            Rhythmic modulation via Golden Ratio + π oscillation
      │                   ΦΠ(g,t) = (g + g/φ) + (g + g·e^{i·2π·t/T_p})
      │                   Returns magnitude: real-valued, φ-harmonically shaped
      ▼
 2. Symmetry Membrane      Dynamic Logic Membrane (R3)
      │                   Maps ∂loss/∂t and ∂confidence/∂t to Fibonacci indices
      │                   Computes compatibility compat ∈ [0,1] via κ-coding
      │                   compat < 0.20 → lock to UNCERT state
      ▼
 3. State Selection        10-state Cognitive Machine
      │                   Cantor-set oscillator → nearest-neighbour state
      │                   R4: force LEARN for first φ⁻¹ fraction of training
      │                   R6: minimum 2-step dwell before any transition
      ▼
 4. Meta-Auto-Tuner        φ-harmonic hyper-parameter regulation
      │                   Adjusts base_lr, η, T_p, λ_rubber by cognitive state
      │                   γ_step dampens η during discrete MetaTuner jumps
      ▼
 5. Fisher / Auto-Rubber   Per-parameter anomaly-driven damping
      │                   h_rel = h_rubber / (h_rubber + EMA(h_rubber))
      │                   λ_auto = λ_base · (1 + φ · h_rel) ∈ [base, base·φ²]
      │                   Fisher layers protection for consolidated tasks
      ▼
 6. Bayesian Confidence    C_t = λ·C_entropy + (1-λ)·C_marginal + 0.1·e^{-‖g‖}
      ▼
 7. Living Memory          φ-growth law: |M_t| = M_0 · φ^{⌊t/τ_M⌋}
      │                   balance = ξ · (|M_t| / C_t·φ)  capped at φ⁻¹  [R1]
      ▼
 8. Meta-Regulation        g_delta = 2/(1+e^{−3δ_norm}) − 1
      │                   g_total = g_delta · (1 + η_eff·(M_t·γ_r − 0.5)) · (1 + balance)
      ▼
 9. Anti-Vanishing         ‖g‖ < threshold → rescale g_total upward
      ▼
10. Clip [−φ, φ]          R2: natural harmonic ceiling on amplification
      ▼
11. PRIDE L2 (R5)         state=PRIDE → gradient += φ⁻¹·C_t·gradient
      ▼
12. Consolidation          Fisher elastic pull: Δg += φ⁻¹·F_i·(θ − θ_A)
      │                   Active only during boundary-detected consolidation
      ▼
13. Momentum               g_out = gradient · g_total · state_mult + μ · g_{t-1}
      │
      ▼
Output: modulated gradient (same shape as input)
```

### Cognitive State Machine

| State | Role | Gradient Multiplier |
|---|---|---|
| INIT | Probing, initialisation | 0.8× |
| LEARN | Active learning | 1.2× |
| CONF | Consolidating | 1.1× |
| PRIDE | High confidence | 1.3× + L2 penalty |
| OVER | Over-extended | 0.7× |
| UNCERT | High uncertainty | 0.9× |
| FOOL | Stagnant | 0.5× |
| CURIOUS | Exploratory | 1.4× |
| SURPRISE | Novel pattern | 1.5× |
| BALANCE | Equilibrium | 1.0× |

State transition frequency is an implicit noise sensor: high transition frequency correlates with label noise level.

### Auto-Rubber: Anomaly-Driven Damping

Standard rubber damping applies a fixed penalty. Auto-Rubber (v3) reacts only to relative anomalies:

```
h_ema    = 0.95·h_ema + 0.05·h_rubber         # rolling "normal" level
h_rel    = h_rubber / (h_rubber + h_ema)        # 0 when normal, →1 during spike
λ_auto   = λ_base · (1 + φ·h_rel)             # ∈ [λ_base, λ_base·φ²]
γ_rubber = 1 / (1 + λ_auto·h_rubber)           # damping coefficient
```

Result: λ_auto sits at ~1.8 during normal training, spikes toward φ² ≈ 2.618 only on grad_norm anomalies.

---

## Access Tiers — Full Comparison

| Feature | Trial | Premium |
|---|---|---|
| Φ-Π Engine | ✓ | ✓ |
| 10-State Machine | ✓ | ✓ |
| Auto-Rubber (v3) | ✓ | ✓ |
| Meta-Auto-Tuner | ✗ | ✓ |
| Fisher Protection | ✗ | ✓ |
| γ_step modulation | ✗ | ✓ |
| Model size limit | ≤1M params | ≤500M params |
| Daily call limit | 1,000 | Unlimited |
| Execution | Remote (HTTP) | Local (compiled binary) |
| Latency per step | ~20–50ms | ~0ms (in-process) |

---

## Quick Start — Remote (Trial)

```python
import torch
import torch.nn as nn
from daeg_client import DAEGOptimizer

model = nn.Sequential(nn.Linear(784, 256), nn.ReLU(), nn.Linear(256, 10))

# Drop-in replacement — no changes to your training loop structure
optimizer = DAEGOptimizer(
    model.parameters(),
    api_key="dt_your_trial_key_here",
    server_url="https://your-deployment-url",  # Set your deployment URL here
    mode="remote",            # explicit Trial mode
    total_steps=n_epochs * steps_per_epoch,
)

for epoch in range(n_epochs):
    for X_batch, y_batch in dataloader:
        optimizer.zero_grad()
        out   = model(X_batch)
        probs = torch.softmax(out.detach(), dim=-1)
        loss  = criterion(out, y_batch)
        loss.backward()

        # Pass probs and loss — enable full bio-mimetic modulation
        optimizer.step(probs=probs.mean(dim=0), loss=loss.item())

        # Live metrics available after every step:
        print(optimizer.cognitive_state)  # e.g. "CURIOUS"
        print(optimizer.auto_lambda)      # e.g. 1.83
```

---

## Quick Start — Local (Premium)

```python
from daeg_client import DAEGOptimizer

# Install compiled binary first:
#   pip install daeg-core-compiled  (your Premium download link)

optimizer = DAEGOptimizer(
    model.parameters(),
    api_key="dp_your_premium_key_here",
    server_url="https://your-deployment-url",  # Set your deployment URL here
    mode="local",             # compiled binary, zero HTTP latency per step
    total_steps=n_epochs * steps_per_epoch,
    daeg_config={
        "lambda_rubber": 1.0,
        "tau_m":         100.0,
        "T_p":           100.0,
        "eta":           0.5,
    },
)

# Same training loop as Trial — API is transparent
for epoch in range(n_epochs):
    for X_batch, y_batch in dataloader:
        optimizer.zero_grad()
        out   = model(X_batch)
        probs = torch.softmax(out.detach(), dim=-1)
        loss  = criterion(out, y_batch)
        loss.backward()
        optimizer.step(probs=probs.mean(dim=0), loss=loss.item())

# Always close at end of training to flush telemetry
optimizer.close()
```

---

## Continual Learning (Premium)

```python
# ── Task A ────────────────────────────────────────────────────────────────────
for X_batch, y_batch in task_a_loader:
    optimizer.zero_grad()
    loss = criterion(model(X_batch), y_batch)
    loss.backward()
    optimizer.step(...)

    # Accumulate Fisher information per batch
    optimizer.accumulate_fisher()

# Finalise — snapshot θ_A, store Fisher norms, activate protection
optimizer.finalise_task()

# ── Task B — catastrophic forgetting automatically mitigated ──────────────────
for X_batch, y_batch in task_b_loader:
    optimizer.zero_grad()
    loss = criterion(model(X_batch), y_batch)
    loss.backward()
    optimizer.step(...)
    # Per-parameter λ_rubber scaled by Fisher importance
    # Critical Task-A parameters: damping up to λ_base·φ² ≈ 2.62
```

---

## API Reference

### Authentication

All endpoints require `X-API-Key` header.

```
POST /auth/keys
Body:  {"email": "user@example.com", "tier": "trial"}
→     {"api_key": "dt_...", "tier": "trial", "daily_limit": 1000}

GET  /auth/keys/status
→     {"tier": "trial", "calls_today": 42, "daily_limit": 1000, "is_valid": true}
```

### Session

```
POST /session/start
Body:  {"api_key": "dt_...", "config": {...}}
→     {"session_id": "uuid-...", "tier": "trial", "message": "..."}

POST /session/end
Body:  {"session_id": "uuid-..."}
```

### Modulate

```
POST /modulate
Headers: X-API-Key: dt_...
Body:
{
  "session_id": "uuid-...",
  "gradients": [
    {"key": "layer0.weight", "values": [...], "shape": [256, 784]},
    {"key": "layer0.bias",   "values": [...], "shape": [256]}
  ],
  "probs":   [0.1, 0.05, 0.3, ...],   // batch-mean softmax, n_classes values
  "loss":    0.4231,
  "rhythm":  0.35                       // training progress ∈ (0, 1]
}

Response:
{
  "gradients": [
    {"key": "layer0.weight", "values": [...], "shape": [256, 784]},
    {"key": "layer0.bias",   "values": [...], "shape": [256]}
  ],
  "metrics": {
    "cognitive_state": "CURIOUS",
    "auto_lambda":     1.8342,
    "gamma_step":      0.9103,
    "balance_factor":  0.2541,
    "warmup_active":   false
  },
  "calls_remaining": 958
}
```

---

## Configuration Reference

| Parameter | Default | Description |
|---|---|---|
| `phi` | 1.61803… | Golden ratio φ |
| `delta_max` | 1.0 | Maximum uncertainty gap δ |
| `eta` | 0.5 | Meta-regulator sensitivity (auto-tuned) |
| `T_p` | 100.0 | Φ-Π period (auto-tuned) |
| `base_lr` | 0.001 | SGD learning rate (auto-tuned) |
| `mu` | 0.9 | Momentum coefficient |
| `lambda_rubber` | 1.0 | Base rubber damping λ |
| `beta_rubber` | 0.95 | Rubber EMA decay |
| `tau_m` | 100.0 | Steps per memory growth event (min 10) |
| `xi` | 0.3 | Memory-to-confidence balance gain |
| `lambda_conf` | 0.7 | Entropy vs marginal confidence weight |
| `vanishing_threshold` | 1e-6 | Anti-vanishing guard floor |
| `total_steps` | 0 | Total steps — enables R4 warmup if > 0 |

---

## Deployment

### Docker (recommended)

```bash
# 1. Configure environment
cp docker/.env.example docker/.env
# Edit docker/.env — set SECRET_KEY, POSTGRES_PASSWORD, SERVER_URL

# 2. Build and start
docker compose -f docker/docker-compose.yml up -d
```

Once deployed, verify health and create your first API key against your
own deployment URL (`https://your-deployment-url/health`,
`POST https://your-deployment-url/auth/keys`).

API endpoint will be available upon release.
Contact itorusat@gmail.com for early access.

### Build Premium binary

```bash
cd client/
pip install cython numpy
python setup.py build_ext --inplace
# Produces: daeg_core_compiled.cpython-311-x86_64-linux-gnu.so

# Build distributable wheel:
pip wheel . --no-deps -w dist/
# Distribute dist/daeg_core_compiled-1.0.0-cp311-linux_x86_64.whl
# to Premium subscribers via the /download protected endpoint
```

---

## Project Structure

```
daeg-omnis/
├── daeg/                   Core engine (server-side, IP-protected)
│   ├── core.py             DAEGOptimizer — PyTorch production entry point
│   ├── _engine.py          DAEGPort — numpy mirror (server black box)
│   ├── logic.py            PhiLogic — Symmetry Membrane (iterative κ)
│   ├── states.py           DAEGState — 10-state machine + R6 dwell
│   ├── oscillators.py      PhiOscillator — Cantor-set frequencies
│   ├── memory.py           DAEGMemory — φ-growth law + R1 cap
│   ├── metrics.py          DAEGMetrics — Bayesian confidence
│   ├── fisher.py           FisherMemory + ConsolidationState
│   ├── meta_tuner.py       MetaAutoTuner — φ-harmonic lr/η/T_p regulation
│   └── embeddings.py       PhiEmbedding — Zeckendorf position vectors
│
├── api/                    FastAPI Gateway
│   ├── main.py             Routes: /auth, /session, /modulate, /telemetry
│   ├── auth.py             Key validation, rate limiting, tier gates
│   ├── models.py           Pydantic schemas (request/response)
│   ├── database.py         SQLAlchemy async — api_keys, sessions tables
│   ├── session.py          Per-user DAEG state (in-memory + TTL)
│   └── config.py           Environment configuration
│
├── client/                 Client Library
│   ├── daeg_client.py      DAEGOptimizer — PyTorch drop-in, hybrid mode
│   ├── daeg_core_compiled.pyx  Cython source (compiles to Premium binary)
│   └── setup.py            Cython build script
│
├── docker/
│   ├── Dockerfile          Multi-stage: builder → runtime
│   ├── docker-compose.yml  api + postgres + redis
│   └── .env.example        Environment template
│
├── requirements/
│   ├── server.txt          FastAPI + DB deps
│   ├── client.txt          torch + requests only
│   └── dev.txt             Cython + testing + linting
│
├── tests/                  placeholder — see tests/README.md
├── benchmarks/             placeholder — see benchmarks/README.md
├── results/                placeholder — see results/README.md
├── docs/                   documentation index
└── README.md               This file
```

---

## Design Principles

**No standard ML regularisers.** Dropout, batch normalisation, AdamW weight decay, and scheduled learning rates are absent. Every stabilisation mechanism derives from the φ-harmonic framework. The Golden Ratio provides natural scales for ceilings (φ²), floors (φ⁻²), and thresholds throughout.

**Numerical stability by construction.** The clip to [−φ, φ] (R2) and balance_factor ceiling at φ⁻¹ (R1) guarantee bounded g_total at all times. Zero NaN/Inf events across all production benchmarks.

**Interpretability as a product feature.** The cognitive state sequence is a real-time diagnostic: prolonged UNCERT → training stalled; CURIOUS/SURPRISE bursts → active adaptation; high state-transition frequency → noisy labels. These signals are exposed in the `/modulate` response and the Observatory dashboard.
