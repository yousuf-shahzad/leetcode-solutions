from copy import deepcopy

from solution import Solution


def run_cases(solve, cases):
    for name, args, expected in cases:
        actual = solve(*deepcopy(args))
        if actual != expected:
            raise AssertionError(
                f"{name}: expected {expected!r}, got {actual!r}"
            )


def solve_merge(nums1, m, nums2, n):
    Solution().merge(nums1, m, nums2, n)
    return nums1


def test_examples():
    cases = [
        (
            "Example 1",
            ([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3),
            [1, 2, 2, 3, 5, 6],
        ),
        ("Example 2", ([1], 1, [], 0), [1]),
        ("Example 3", ([0], 0, [1], 1), [1]),
    ]
    run_cases(solve_merge, cases)


if __name__ == "__main__":
    test_examples()
    print("Examples passed.")
