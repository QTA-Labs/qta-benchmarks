"""Sparse Clifford workloads and equal-width, layout-aware verification."""
from qiskit import QuantumCircuit
from qiskit.quantum_info import Clifford


def network(width):
    circuit = QuantumCircuit(width)
    for offset in (1, 3, 2):
        for i in range(0, width - offset, 2):
            circuit.cx(i, i + offset)
    return circuit


def equivalent(source, routed):
    n = source.num_qubits
    if routed.num_qubits != n or source.layout is not None:
        raise ValueError("Expected logical source and no auxiliary wires")
    if routed.layout is None:
        return bool(Clifford(source) == Clifford(routed))

    def indices(mapping):
        if sorted(mapping) != list(range(n)):
            raise ValueError("Expected a complete permutation")
        return mapping + [i+n for i in mapping]

    # Rows encode input generators, columns encode their output Paulis.
    rows = indices(routed.layout.initial_index_layout())
    columns = indices(routed.layout.final_index_layout()) + [2*n]
    actual = Clifford(routed).tableau[rows][:, columns]
    return bool((Clifford(source).tableau == actual).all())
