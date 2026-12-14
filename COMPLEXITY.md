# Algorithm complexity

Draft worksheet. Replace each question with your own one-line reason after reviewing the code.

- n counts input items. For positive k, m = min(k, n).
- V counts towns and E counts undirected roads.
- Assume constant-time keys and comparisons, fixed-width VPS IDs and average-case hashing.
- Space includes the returned result and excludes the input.

| Function | Time | Space | Reason to explain |
| --- | --- | --- | --- |
| binary_search | O(log n) | O(1) | How much of the search interval survives each comparison? |
| merge_sort | O(n log n) | O(n) | How much merging happens per level, and which slices coexist? |
| find_duplicates | O(n) expected | O(n) | Why do seven passes and ordering a bounded alphabet keep the cost linear? |
| top_k_heaviest | O(n log(m + 1)) | O(m) | How many candidates can the heap retain? What happens when k reaches n? |
| shortest_route | O((V + E) log(V + 1)) | O(V + E) | How many distance improvements can add heap entries, including stale entries? |

For k <= 0 the ranking function returns immediately in constant time and space.
