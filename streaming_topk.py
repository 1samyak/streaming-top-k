"""Bounded-memory largest-k selection."""
from heapq import heappush, heapreplace
from itertools import count


class TopK:
    def __init__(self, k, *, key=None):
        if not isinstance(k, int) or isinstance(k, bool) or k < 0:
            raise ValueError("k must be a nonnegative integer")
        self.k = k
        self.key = key if key is not None else lambda value: value
        self._heap = []
        self._serial = count()

    def add(self, item):
        serial = next(self._serial)
        if not self.k:
            return self
        entry = (self.key(item), -serial, item)
        if len(self._heap) < self.k:
            heappush(self._heap, entry)
        elif entry[:2] > self._heap[0][:2]:
            heapreplace(self._heap, entry)
        return self

    def extend(self, iterable):
        for item in iterable:
            self.add(item)
        return self

    def items(self):
        """Return a descending-key list; earlier stream order wins ties."""
        return [entry[2] for entry in sorted(self._heap, reverse=True)]
