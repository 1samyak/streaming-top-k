import unittest
from streaming_topk import TopK


class TestTopK(unittest.TestCase):
    def test_stream(self):
        heap = TopK(3).extend(iter([5, 3, 8, 6, 10, 7]))
        self.assertEqual(heap.items(), [10, 8, 7])

    def test_tie_order(self):
        values = [{"x": 2, "id": x} for x in "abc"]
        self.assertEqual([x["id"] for x in TopK(2, key=lambda x: x["x"]).extend(values).items()],
                         ["a", "b"])

    def test_custom_key(self):
        self.assertEqual(TopK(2, key=len).extend(["a", "bbb", "cc"]).items(), ["bbb", "cc"])

    def test_zero_and_underfull(self):
        self.assertEqual(TopK(0).extend([1, 2]).items(), [])
        self.assertEqual(TopK(5).extend([3, 1]).items(), [3, 1])

    def test_negative_k(self):
        with self.assertRaises(ValueError):
            TopK(-1)

    def test_against_sort(self):
        import random
        values = [random.Random(i).randrange(100) for i in range(200)]
        self.assertEqual(TopK(9).extend(values).items(), sorted(values, reverse=True)[:9])


if __name__ == "__main__":
    unittest.main()
