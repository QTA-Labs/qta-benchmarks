"""Small-circuit checks for a local QTA SDK checkout."""
import argparse
import csv
from importlib.metadata import version
from pathlib import Path
from time import perf_counter_ns

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.transpiler import CouplingMap

from qta_sdk import Optimizer


def examples():
    fan = QuantumCircuit(5)
    fan.h(0)
    for i in range(1, 5):
        fan.cx(0, i)
    yield "fan", fan
    pairs = QuantumCircuit(5)
    for i in range(5):
        pairs.ry((i+1)/7, i)
        pairs.cx(i, (i+2) % 5)
    yield "pairs", pairs


def run(path):
    rows = []
    for name, create in (("line", CouplingMap.from_line), ("ring", CouplingMap.from_ring)):
        for case, qc in examples():
            optimizer = Optimizer(coupling_map=create(qc.num_qubits))
            start = perf_counter_ns()
            result = optimizer.optimize(qc)
            elapsed = perf_counter_ns()-start
            if not Operator.from_circuit(result.circuit).equiv(Operator(qc)):
                raise ValueError(f"Operator mismatch for {name}/{case}")
            for trial in result.trials:
                rows.append(dict(topology=name, case=case, seed=trial.seed,
                                 cx=trial.two_qubit, depth=trial.depth,
                                 winner=trial == result.metrics, batch_ns=elapsed,
                                 qiskit=version("qiskit"), sdk=version("qta-sdk")))
    with Path(path).open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
