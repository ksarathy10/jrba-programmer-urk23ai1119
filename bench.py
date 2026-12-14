"""Compare 500 successful lookups using identical targets for each method."""

import random
from time import perf_counter

from algorithms import binary_search


# AI-assisted (ChatGPT Codex)
def main():
    rng = random.Random(42)
    print(f"{'n':>10} {'list (ms)':>12} {'binary (ms)':>12} {'set (ms)':>12}")
    for n in (1_000, 10_000, 100_000, 1_000_000):
        numbers = list(range(n))
        members = set(numbers)
        targets = [rng.randrange(n) for _ in range(500)]

        start = perf_counter()
        linear = [x in numbers for x in targets]
        after_list = perf_counter()
        binary = [binary_search(numbers, x) != -1 for x in targets]
        after_binary = perf_counter()
        hashed = [x in members for x in targets]
        finish = perf_counter()

        assert linear == binary == hashed and all(linear)
        print(f"{n:10,} {(after_list-start)*1000:12.4f} "
              f"{(after_binary-after_list)*1000:12.4f} "
              f"{(finish-after_binary)*1000:12.4f}")


if __name__ == "__main__":
    main()
