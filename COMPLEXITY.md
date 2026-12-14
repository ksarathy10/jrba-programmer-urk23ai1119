# Algorithm complexity

| Function | Time | Space | Reason |
|---|---|---|---|
| `binary_search` | O(log n) | O(1) | In every step, the search range is reduced by half. This helps find the target quickly without checking every element. It only uses a few variables to store the indices. |
| `merge_sort` | O(n log n) | O(n) | The array is repeatedly divided into smaller parts and then merged in sorted order. At each level, all elements are processed, and additional memory is needed to store the temporary arrays during merging. |
| `find_duplicates` | O(n) expected | O(n) | The function checks the IDs and uses sets to identify elements that appear more than once. It also groups IDs based on their characters and processes a fixed number of buckets, keeping the overall time linear. |
| `top_k_heaviest` | O(n log(m + 1)) | O(m) | A heap is used to maintain only the required number of heaviest parcels instead of sorting the entire collection. Each new parcel may require a heap update, and the heap stores at most m elements. |
| `shortest_route` | O((V + E) log(V + 1)) | O(V + E) | Dijkstra's algorithm checks the available roads and updates the shortest known distance to each town. A priority queue helps select the next town efficiently, while dictionaries store the distances and previous towns needed to construct the shortest route. |

## Assumptions

- n represents the total number of input elements. Space complexity includes the output but excludes the original input.
- Comparisons and key calculations take constant time. Dictionary and set operations take constant time on average. VPS IDs contain seven characters.
- For positive k, m = min(k, n). When k is greater than or equal to n, all elements are sorted. When k is zero or negative, the function returns immediately.
- V represents the number of towns, and E represents the number of undirected roads. All road lengths are nonnegative, and there is at most one road between any two towns.
