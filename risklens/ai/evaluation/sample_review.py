"""Human-review sampling harness -- pulls a random sample of AI decisions for manual audit."""
import random


def sample_for_review(items: list, sample_rate: float = 0.1) -> list:
    n = max(1, int(len(items) * sample_rate))
    return random.sample(items, min(n, len(items)))
