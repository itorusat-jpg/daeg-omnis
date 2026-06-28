# Benchmarks — placeholder

This product (the commercial API/client/dashboard ecosystem) does not have
its own benchmark scripts checked into this repo — it wraps the same
`daeg/` pipeline that is benchmarked numerically elsewhere:

- `daeg-omnis-archive` — `benchmarks/run_stage2.py` … `run_stage5.py`,
  `run_benchmark.py`, and the `reports/` write-ups (MNIST, Fashion,
  CIFAR, label-noise, continual-learning) with raw CSV results.
- The README's "Validated Results" table summarises the noise-robustness
  numbers from that benchmark suite.

TODO: add a benchmark here specifically exercising the HTTP `/modulate`
API (latency, throughput under the Trial/Premium tiers) — the research
benchmarks above all call `DAEGOptimizer` in-process, not through the API.
