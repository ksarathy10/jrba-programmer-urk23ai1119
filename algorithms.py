"""Search, sorting and route planning for Vaigai Parcel Service."""

import heapq


# AI-assisted (ChatGPT Codex)
def binary_search(sorted_items, target):
    """Return the target's index in ascending order, or -1 if absent."""
    low, high = 0, len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# AI-assisted (ChatGPT Codex)
def merge_sort(items, key=None):
    """Return a new, stably sorted list in ascending key order."""
    if len(items) < 2:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        a = left[i] if key is None else key(left[i])
        b = right[j] if key is None else key(right[j])
        # Take the left item on ties to preserve its earlier position.
        if b < a:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# AI-assisted (ChatGPT Codex)
def find_duplicates(ids):
    """Return repeated parcel IDs once each, in alphabetical order."""
    seen = set()
    repeated = set()
    for parcel_id in ids:
        if parcel_id in seen:
            repeated.add(parcel_id)
        seen.add(parcel_id)

    # Stable radix passes from right to left. VPS IDs have seven characters.
    result = list(repeated)
    width = max(map(len, result), default=0)
    for position in reversed(range(width)):
        buckets = {}
        for parcel_id in result:
            char = parcel_id[position:position + 1]
            buckets.setdefault(char, []).append(parcel_id)
        # Only the alphabet is sorted, independent of the number of IDs.
        result = [item for char in sorted(buckets) for item in buckets[char]]
    return result


# AI-assisted (ChatGPT Codex)
def top_k_heaviest(parcels, k):
    """Return up to k parcel IDs by descending weight, then ascending ID."""
    if k <= 0:
        return []
    ranked = heapq.nsmallest(k, parcels, key=lambda pair: (-pair[1], pair[0]))
    return [parcel_id for parcel_id, weight in ranked]


# AI-assisted (ChatGPT Codex)
def build_graph(rows):
    """Build a two-way map of towns and road distances."""
    graph = {}
    for a, b, km in rows:
        graph.setdefault(a, {})[b] = km
        graph.setdefault(b, {})[a] = km
    return graph


# AI-assisted (ChatGPT Codex)
def shortest_route(graph, start, end):
    """Use Dijkstra's algorithm to return (km, path) or (None, []) if disconnected."""
    for town in (start, end):
        if town not in graph:
            raise ValueError(f"Unknown town: {town}")

    distances = {start: 0}
    previous = {start: None}
    queue = [(0, start)]
    while queue:
        km, town = heapq.heappop(queue)
        if km != distances[town]:
            continue
        if town == end:
            path = []
            while town is not None:
                path.append(town)
                town = previous[town]
            return km, path[::-1]
        for neighbour, length in graph[town].items():
            candidate = km + length
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                previous[neighbour] = town
                heapq.heappush(queue, (candidate, neighbour))
    return None, []
