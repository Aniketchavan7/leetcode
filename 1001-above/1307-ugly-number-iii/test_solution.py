import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "a", "b", "c", "expected"),
    [
        (3, 2, 3, 5, 4),
        (4, 2, 3, 4, 6),
        (5, 2, 11, 13, 10),
        (1, 2, 3, 5, 2),
    ],
)
def test_leetcode_examples(n: int, a: int, b: int, c: int, expected: int) -> None:
    assert Solution().nthUglyNumber(n, a, b, c) == expected


@pytest.mark.parametrize(
    ("n", "a", "b", "c"),
    [
        (20, 2, 3, 5),
        (10, 2, 3, 4),
        (25, 4, 6, 10),
        (40, 7, 9, 11),
    ],
)
def test_matches_brute_force_enumeration(n: int, a: int, b: int, c: int) -> None:
    ugly = [x for x in range(1, 5000) if x % a == 0 or x % b == 0 or x % c == 0]
    assert Solution().nthUglyNumber(n, a, b, c) == ugly[n - 1]


def test_largest_constraint_stays_in_bounds() -> None:
    result = Solution().nthUglyNumber(10**9, 2, 3, 5)
    assert 1 <= result <= 2 * 10**9
