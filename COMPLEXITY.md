# Algorithm complexity

AI-assisted draft by ChatGPT Codex for independent review.
| Function | Time | Space | Reason |
|---|---|---|---|
| `binary_search` | O(log n) | O(1) | Each comparison halves the remaining search range. Only the low, high and middle indices are needed. |
| `merge_sort` | O(n log n) | O(n) | Each of the log n levels copies and merges n items in total. The slices and merged lists held at the same time take linear space. |
| `find_duplicates` | O(n) expected | O(n) | Two sets track seen and repeated IDs. Each of seven passes groups IDs by one character and sorts only a fixed alphabet of bucket keys. |
| `top_k_heaviest` | O(n log(m + 1)) | O(m) | The heap keeps at most m candidates. Updating it costs up to O(log(m + 1)) per parcel, and ordering the final m candidates fits the same total bound. |
| `shortest_route` | O((V + E) log(V + 1)) | O(V + E) | Dijkstra scans each road at most twice. Each improvement can enqueue a distance, leaving older entries in the heap. Two dictionaries track distances and predecessors by town. |

## Assumptions

- `n` counts input items. Space includes the result and excludes the input.
- Comparisons and key calculations take constant time. Dictionary and set operations take constant time on average. VPS IDs have seven characters.
- For positive `k`, `m = min(k, n)`. When `k >= n`, `heapq.nsmallest` sorts all n items. For `k <= 0`, the function returns immediately in constant time and space.
- `V` counts towns and `E` counts undirected roads with nonnegative lengths. The graph stores at most one road per town pair, so E is at most V squared. A heap with O(E + 1) entries therefore takes O(log(V + 1)) time per push or pop.
