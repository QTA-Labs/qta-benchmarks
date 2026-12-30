# QTA Benchmarks

[![Checks](https://github.com/QTA-Labs/qta-benchmarks/actions/workflows/checks.yml/badge.svg)](https://github.com/QTA-Labs/qta-benchmarks/actions/workflows/checks.yml)

Reproduce a routing comparison and inspect every candidate in a CSV file. Check the winning circuits against the original operators.

[Try Studio](https://qta-labs.github.io/qta-studio/) · [SDK](https://github.com/QTA-Labs/qta-sdk) · [Benchmarks](https://github.com/QTA-Labs/qta-benchmarks) · [Ask a question](https://github.com/QTA-Labs/qta-studio/discussions)

## Quick start

Run a local baseline on two synthetic five-qubit circuits using a line
and a ring. Place a checkout of qta-sdk beside this directory. In a clean
Python 3.12 virtual environment run

```sh
python -m pip install ../qta-sdk 'qiskit==2.5.2'
python -m unittest
python compare.py trials.csv
```

Choose a fresh CSV path. Each group uses O3 with seeds 0 through 3.
The report records all candidates, ordered by seed. The winner minimizes
CX count, then depth, then seed. The compiled winner is checked up to global
phase with the initial and final layouts taken into account. This full
operator check is intended only for small circuits.

The batch time in nanoseconds is repeated for each seed of the same group.
It excludes verification. These cases test correctness and reporting.
They do not measure an advantage over O3 or physical processor performance.

## License

[Apache License 2.0](LICENSE)

## Scaling checks

Use `scale.network(n)` to build a sparse CX circuit with offsets 1, 3 and 2.
Pass it and its compiled circuit to `scale.equivalent(source, routed)`.
This compares Clifford tableaux up to global phase, using input and output
layouts separately. It requires equal widths and Clifford operations.
Run `python -m unittest test_scale` for a small operator cross-check and a
deliberate phase error. Suggested widths are 8, 16, 32, 64 and 127.
