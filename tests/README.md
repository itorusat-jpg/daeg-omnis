# Tests — placeholder

This product (the commercial API/client/dashboard ecosystem) does not yet
have its own test suite checked into this repo.

The underlying `daeg/` modulation pipeline is the same code validated by
the test suites in the sibling research repos:
- `daeg-pure` — pytest suite for the 13-stage pipeline, Fisher,
  meta-tuner, continuum, API.
- `daeg-omnis-archive` — benchmark-level numeric validation (MNIST,
  Fashion, CIFAR, label-noise, continual-learning).

TODO: add API-level tests here (auth, session lifecycle, `/modulate`,
`/telemetry`) once the commercial gateway stabilises.
