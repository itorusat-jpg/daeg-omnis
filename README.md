# DAEG OMNIS

Bio-mimetic gradient modulation core, intended as the foundation for a commercial API + client + dashboard ecosystem.

Copyright (c) 2026 Pavlov Kirill Leonidovich <itorusat@gmail.com>
All rights reserved. See LICENSE.

## Status

**Work in progress — not usable as a package yet.**

- `daeg/__init__.py` is currently empty (0 bytes): `import daeg` exports
  nothing. You must import directly from submodules (see Usage below).
- **No test suite exists in this repo.** `tests/`, `results/`, and
  `benchmarks/` previously contained only placeholder `README.md` files
  (no code) and have been removed as empty scaffolding — nothing was
  lost, there was nothing there to run.
- The `api/`, `client/`, `web/`, and `docker/` directories describe a
  planned commercial deployment (auth, billing tiers, compiled Premium
  binary, hosted dashboard). None of it has been deployed or verified
  end-to-end — treat every "Coming soon" claim, pricing tier, and
  benchmark number from earlier drafts of this README as aspirational,
  not measured.
- The core gradient-modulation pipeline (`daeg/core.py` and its
  dependencies) is architecturally similar to the validated pipelines in
  `daeg-pure` / `daeg` (unified), but has not itself been exercised by
  any test in this repo.

## Install

```bash
pip install -e .
```

## Usage

`daeg/__init__.py` exports nothing yet, so import from the submodule
directly:

```python
from daeg.core import DAEGOptimizer

optimizer = DAEGOptimizer(...)  # see daeg/core.py docstring for config
```

Do not rely on this until it has its own test coverage — for a
validated equivalent, use the `daeg` (unified) or `daeg-pure` package
instead.

## Tests

None. This is the top item to fix before this repo is usable —
port or write a real test suite covering `daeg/core.py` and its
dependencies before relying on this package.

## Contact

itorusat@gmail.com
