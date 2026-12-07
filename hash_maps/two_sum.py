"""
Problem: Two Sum (https://leetcode.com/problems/two-sum/)
Difficulty: Easy
Topic: Hash map

Problem summary:
    Given a list of integers and a target, return the indexes of the two
    numbers that add up to the target. Exactly one solution exists, and the
    same element can't be used twice.

Clarifying questions:
    - Can there be negative numbers or duplicates? (Yes)
    - Is exactly one solution guaranteed? (Yes)
    - Is the list sorted? (No)

Brute force:
    Check every pair with two nested loops.
    Time O(n^2), Space O(1).

Optimized approach:
    Walk the list once. For each number, the partner we need is
    target - number. Keep a dict of numbers already seen and their indexes,
    so checking for the partner takes O(1). Check before storing, so a
    number never pairs with itself.

Complexity:
    Time:  O(n)  one pass; each dict lookup is O(1) on average
    Space: O(n)  the dict can hold up to n numbers
    Trade-off: extra memory for a faster solution.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i

    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]          # duplicates
    assert two_sum([-1, 4, 5], 3) == [0, 1]      # negatives
    assert two_sum([1, 2], 10) == []             # no solution
    print("All tests passed")
