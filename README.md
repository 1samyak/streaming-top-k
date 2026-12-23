# Streaming Top K

Keep the largest k items from a stream without retaining all observations; optional custom key and stable tie ordering.

## Use

Python 3.10+; no external dependencies. From this directory:

```python
from streaming_topk import TopK

best = TopK(2)
for value in [5, 1, 9, 4, 9]:
    best.add(value)
assert best.items() == [9, 9]
```

## Tests

```sh
python -m unittest -v
```

## Design and limitations

Uses O(k) storage and O(log k) per accepted update; items() sorts the retained items in O(k log k). Duplicates are not removed. Keys must be mutually orderable and must not have NaN or inconsistent comparison semantics. The key is evaluated at insertion and should not depend on mutable state. Global top-k is maintained, not a sliding window.

## License

MIT.
