"""
api/session.py — Stateful DAEG session management for DAEG OMNIS API.

Each authenticated session holds a live DAEGPort instance preserving:
  - h_rubber, h_ema            (rubber memory)
  - cognitive state + dwell    (state machine)
  - prev_loss, prev_conf       (meta-regulator history)
  - Fisher snapshot            (Premium only)

Sessions are stored in an in-process LRU dict with TTL eviction.
For multi-replica deployments replace with Redis (same interface).
"""

from __future__ import annotations

import json
import sys
import uuid
from datetime import datetime, timezone
from typing import Any

from api.config import get_settings
from api.models import DAEGConfig, Tier
from api.auth import get_enabled_features

# Import the numpy DAEG engine — this is the server-side "black box"
sys.path.insert(0, "/app")          # Docker working dir
try:
    from daeg._engine import DAEGPort
except ImportError:
    # Development fallback: look relative to this file
    import os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    from daeg._engine import DAEGPort

settings = get_settings()


# ── In-memory session store (replace with Redis for horizontal scaling) ────────

_store: dict[str, "_Session"] = {}


class _Session:
    def __init__(self, session_id: str, tier: Tier, config: DAEGConfig):
        self.session_id  = session_id
        self.tier        = tier
        self.config      = config
        self.features    = get_enabled_features(tier)
        self.created_at  = datetime.now(timezone.utc)
        self.last_active = self.created_at
        self.step        = 0

        # Build the server-side DAEG config dict
        cfg = _to_daeg_cfg(config)
        self.daeg = DAEGPort(cfg)

        # Apply feature gates: disable subsystems for Trial
        if not self.features["meta_tuner"]:
            # Freeze MetaTuner by setting min_dwell to a value that never fires
            self.daeg.meta_tuner.min_dwell = 10_000_000

        if not self.features["gamma_step"]:
            # Disable γ_step by pinning _lam_step to 0 (no damping)
            self.daeg._lam_step = 0.0

    def touch(self) -> None:
        self.last_active = datetime.now(timezone.utc)
        self.step       += 1

    @property
    def age_seconds(self) -> float:
        return (datetime.now(timezone.utc) - self.last_active).total_seconds()

    def is_expired(self) -> bool:
        return self.age_seconds > settings.SESSION_TTL_SECONDS


def _to_daeg_cfg(c: DAEGConfig) -> dict:
    return {
        "meta_regulator": {
            "phi": c.phi, "delta_max": c.delta_max, "eta": c.eta,
        },
        "model_params": {
            "vanishing_threshold": c.vanishing_threshold,
            "mu": c.mu, "lambda_conf": c.lambda_conf, "base_lr": c.base_lr,
        },
        "rubber_params": {"beta": c.beta_rubber, "lambda_rubber": c.lambda_rubber},
        "phi_pi_params": {"T_p": c.T_p},
        "states":        {"theta_pride": 0.8, "theta_fool": 0.3, "epsilon_loss": 0.01},
        "memory_system": {"m_0": 0.1, "tau_m": c.tau_m, "xi": c.xi, "t_0": 1.0},
        "training":      {"total_steps": c.total_steps},
    }


# ── Public session API ─────────────────────────────────────────────────────────

def create_session(tier: Tier, config: DAEGConfig) -> str:
    """Create a new DAEG session; returns session_id."""
    _evict_expired()
    sid = str(uuid.uuid4())
    _store[sid] = _Session(sid, tier, config)
    return sid


def get_session(session_id: str) -> _Session:
    """Retrieve an active session or raise KeyError."""
    _evict_expired()
    sess = _store.get(session_id)
    if sess is None or sess.is_expired():
        _store.pop(session_id, None)
        raise KeyError(f"Session '{session_id}' not found or expired")
    return sess


def close_session(session_id: str) -> None:
    _store.pop(session_id, None)


def _evict_expired() -> None:
    """Remove all expired sessions from the store."""
    expired = [sid for sid, s in _store.items() if s.is_expired()]
    for sid in expired:
        del _store[sid]


def active_session_count() -> int:
    _evict_expired()
    return len(_store)
