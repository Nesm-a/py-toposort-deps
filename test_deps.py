import unittest
from deps import toposort, CycleError


class DepsTest(unittest.TestCase):
    def test_order(self):
        g = {"app": ["lib", "utils"], "lib": ["core"], "utils": ["core"], "core": []}
        order = toposort(g)
        for name, deps in g.items():
            for d in deps:
                self.assertLess(order.index(d), order.index(name))

    def test_unlisted_dependency(self):
        self.assertEqual(toposort({"a": ["b"]}), ["b", "a"])

    def test_cycle(self):
        with self.assertRaises(CycleError):
            toposort({"a": ["b"], "b": ["c"], "c": ["a"]})

    def test_empty(self):
        self.assertEqual(toposort({}), [])


if __name__ == "__main__":
    unittest.main()
