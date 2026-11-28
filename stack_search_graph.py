from collections import deque


def valid_parentheses(s: str) -> bool:
    """O(n) time, O(n) space."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []

    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False

    return not stack


def binary_search(nums: list[int], target: int) -> int:
    """O(log n) time, O(1) space."""
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """O(V + E) time, O(V) space."""
    visited = {start}
    queue = deque([start])
    order: list[str] = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order
