r"""Question 1 — Find All Unique Pairs with Target Sum
Problem statement
Given an integer array nums sorted in non-decreasing order and an integer target, identify all distinct pairs of elements whose cumulative sum equals the specified target.

Each pair must consist of elements occupying two distinct indices. Although the input array may contain duplicate elements, the resulting collection must not contain duplicate value pairs.

Return an empty list if no such pair exists.
Example 1
Input:
nums = [-5, -3, -3, 0, 1, 2, 2, 4, 4, 6, 8]
target = 3
output:
[(-5, 8), (-3, 6), (1, 2)]

Example 2
Input:
nums = [2, 2, 2, 2, 2]
target = 4

output:
[(2, 2)]

Example 3
Input:
nums = [1, 3, 5, 7, 9]
target = 20

nums = [1, 3, 5, 7, 9]
target = 20

Output:
[]

[]



Constraints
- \(0 \leq n \leq 10^5\)
- \(-10^9 \leq nums[i] \leq 10^9\)
- The input array is guaranteed to be sorted in non-decreasing order.
- The original array must remain unmodified.
- The utilization of auxiliary hash-based data structures, such as dictionaries and sets, is prohibited.
- An element must not be paired with itself at the same index.

Expected complexity
Metric	Requirement
Time complexity	O(n)
Auxiliary space	O(1), excluding output

def find_unique_pairs(
    nums: list[int],
    target: int
) -> list[tuple[int, int]]:
    ...

Evaluation criteria: Correctness, edge-case handling, algorithmic efficiency, readability, PEP8 compliance, Flake8 compliance and maintainability.

"""

def find_unique_pairs(
    nums: list[int],
    target: int
) -> list[tuple[int, int]]:
    if len(nums) < 2:
        return []

    left = 0
    right = len(nums) - 1
    result = []

    while left < right:
        current_sum = nums[left] + nums[right]
        if current_sum == target:
            result.append((nums[left], nums[right]))
            left += 1
            right -= 1

            while left < right and nums[left] == nums[left - 1]:
                left += 1

            while left < right and nums[right] == nums[right + 1]:
                right -= 1

        elif current_sum < target:
            left += 1

        else:
            right -= 1
    return result


nums = [-5, -3, -3, 0, 1, 2, 2, 4, 4, 6, 8]
target = 3

print(find_unique_pairs(nums, target))