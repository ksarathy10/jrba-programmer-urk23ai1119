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
