def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """O(n) time, O(n) space."""
    seen: dict[int, int] = {}
    for i, value in enumerate(nums):
        needed = target - value
        if needed in seen:
            return seen[needed], i
        seen[value] = i
    return None


def longest_unique_substring_length(s: str) -> int:
    """Sliding window. O(n) time, O(k) space."""
    last_seen: dict[str, int] = {}
    left = 0
    best = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)

    return best
