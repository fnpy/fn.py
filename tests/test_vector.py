import unittest

from fn.immutable import Vector
from fn.uniform import reduce


class VectorTestCase(unittest.TestCase):

    def test_cons_operation(self):
        v = Vector()
        self.assertEqual(0, len(v))
        v1 = v.cons(10)
        self.assertEqual(1, len(v1))
        self.assertEqual(0, len(v))  # previous value didn't change
        up = reduce(lambda acc, el: acc.cons(el), range(513), Vector())
        self.assertEqual(513, len(up))

    def test_assoc_get_operations(self):
        v = Vector()
        v1 = v.assoc(0, 10)
        v2 = v1.assoc(1, 20)
        v3 = v2.assoc(2, 30)
        self.assertEqual(10, v3.get(0))
        self.assertEqual(20, v3.get(1))
        self.assertEqual(30, v3.get(2))
        # check persistence
        v4 = v2.assoc(2, 50)
        self.assertEqual(30, v3.get(2))
        self.assertEqual(50, v4.get(2))
        # long vector
        up = reduce(lambda acc, el: acc.assoc(el, el*2), range(1500), Vector())
        self.assertEqual(2800, up.get(1400))
        self.assertEqual(2998, up.get(1499))

    def test_pop_operations(self):
        v = reduce(lambda acc, el: acc.cons(el), range(2000), Vector())
        self.assertEqual(1999, len(v.pop()))
        self.assertEqual(list(range(1999)), list(v.pop()))

    def test_vector_iterator(self):
        v = reduce(lambda acc, el: acc.assoc(el, el+1), range(1500), Vector())
        self.assertEqual(list(range(1, 1501)), list(v))
        self.assertEqual(1125750, sum(v))

    def test_index_error(self):
        v = reduce(lambda acc, el: acc.assoc(el, el+2), range(50), Vector())
        self.assertRaises(IndexError, v.get, -1)
        self.assertRaises(IndexError, v.get, 50)
        self.assertRaises(IndexError, v.get, 52)

    def test_setitem_should_not_be_implemented(self):
        def f():
            v = Vector().cons(20)
            v[0] = 10
        self.assertRaises(NotImplementedError, f)

    def test_iteration_including_none(self):
        v = Vector()
        values = []
        for i in range(1060):
            if i in (0, 1, 31, 32, 33, 64, 1056, 1057):
                self.assertEqual(values, list(v))
            value = None if i in (0, 31, 34, 1055) else i
            values.append(value)
            v = v.cons(value)
        self.assertEqual(values, list(v))

    def test_subvector_operation(self):
        v = reduce(lambda acc, el: acc.cons(el), range(1100), Vector())
        for start, end in [(0, 0), (31, 67), (1023, 1057), (1098, None)]:
            part = v.subvec(start, end)
            self.assertIsInstance(part, Vector)
            self.assertEqual(list(range(1100))[start:end], list(part))
        self.assertEqual(31, v.subvec(31, 67).get(0))
        self.assertEqual(1100, len(v))
        for start, end in [(-1, 1), (4, 3), (1, 1101)]:
            self.assertRaises(IndexError, v.subvec, start, end)
