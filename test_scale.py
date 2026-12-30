import unittest

from qiskit import transpile
from qiskit.quantum_info import Operator
from qiskit.transpiler import CouplingMap

from scale import equivalent, network


class ScaleTest(unittest.TestCase):
    def test_permutations_and_phase(self):
        src = network(6)
        src.h(1)
        src.s(2)
        out = transpile(src, coupling_map=CouplingMap.from_line(6),
                        initial_layout=[3, 0, 4, 1, 5, 2], seed_transpiler=0,
                        basis_gates=["cx", "rz", "sx", "x"])
        for expected in [True, False]:
            self.assertEqual(equivalent(src, out), expected)
            self.assertEqual(Operator(src).equiv(Operator.from_circuit(out)), expected)
            out.z(1)

    def test_width(self):
        with self.assertRaises(ValueError):
            equivalent(network(5), network(6))
