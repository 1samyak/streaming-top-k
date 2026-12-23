# Streaming top K

To keep the three highest-latency requests from a large log, retaining and sorting the whole log is wasteful. `TopK` stores only the best candidates and keeps the earlier item on equal keys.

## Example

Python 3.10+, no dependencies:

```python
from streaming_topk import TopK
slowest = TopK(3, key=lambda item: item[1])
slowest.extend([("search", 420), ("auth", 15), ("upload", 700), ("export", 420), ("home", 12)])
print(slowest.items())
```

```text
[('upload', 700), ('search', 420), ('export', 420)]
```

The largest keys win; `items()` returns descending order with stable ties. The bounded heap stores O(k) values and accepted updates take O(log k); output sorting takes O(k log k). Duplicates are preserved, mutable key semantics and NaN are unsafe, and this is global top-k, not a sliding window.

```sh
python -m unittest -v
```

MIT.
