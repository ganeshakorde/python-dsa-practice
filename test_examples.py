from arrays_strings import two_sum, longest_unique_substring_length
from intervals import merge_intervals
from stack_search_graph import valid_parentheses, binary_search, bfs


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)


def test_longest_unique():
    assert longest_unique_substring_length("abcabcbb") == 3
    assert longest_unique_substring_length("") == 0


def test_merge_intervals():
    assert merge_intervals([[1, 3], [2, 6], [8, 10], [9, 12]]) == [[1, 6], [8, 12]]


def test_valid_parentheses():
    assert valid_parentheses("([]{})")
    assert not valid_parentheses("(]")


def test_binary_search():
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3, 5], 4) == -1


def test_bfs():
    graph = {"A": ["B", "C"], "B": ["D"], "C": [], "D": []}
    assert bfs(graph, "A") == ["A", "B", "C", "D"]
