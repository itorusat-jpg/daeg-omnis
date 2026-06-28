"""
web/components/state_colors.py — Shared cognitive state visual constants.
Used by both the telemetry page and any component that renders states.
"""

STATE_COLOR: dict[str, str] = {
    "INIT":     "#6C7A89",   # grey-blue    — initialising
    "LEARN":    "#2ECC71",   # green        — active learning
    "CONF":     "#27AE60",   # dark green   — consolidating
    "PRIDE":    "#F1C40F",   # gold         — high confidence
    "OVER":     "#E67E22",   # orange       — over-extended
    "UNCERT":   "#E74C3C",   # red          — high uncertainty
    "FOOL":     "#8E44AD",   # purple       — stagnant
    "CURIOUS":  "#3498DB",   # blue         — exploratory
    "SURPRISE": "#1ABC9C",   # teal         — novel pattern
    "BALANCE":  "#BDC3C7",   # light grey   — equilibrium
}

STATE_MULT: dict[str, float] = {
    "INIT": 0.8, "LEARN": 1.2, "CONF": 1.1, "PRIDE": 1.3,
    "OVER": 0.7, "UNCERT": 0.9, "FOOL": 0.5,
    "CURIOUS": 1.4, "SURPRISE": 1.5, "BALANCE": 1.0,
}

STATE_DESC: dict[str, str] = {
    "INIT":     "Probing — system initialising, reduced learning intensity",
    "LEARN":    "Active learning — gradient flow enhanced",
    "CONF":     "Consolidating — moderate confidence, steady updates",
    "PRIDE":    "High confidence — accelerated learning + L2 penalty active",
    "OVER":     "Over-extended — braking to prevent overfitting",
    "UNCERT":   "High uncertainty — cautious updates, membrane closed",
    "FOOL":     "Stagnant — very low gradient signal, minimal updates",
    "CURIOUS":  "Exploratory — strong adaptation signal detected",
    "SURPRISE": "Novel pattern — maximum responsiveness",
    "BALANCE":  "Equilibrium — neutral steady-state learning",
}

ALL_STATES = list(STATE_COLOR.keys())
