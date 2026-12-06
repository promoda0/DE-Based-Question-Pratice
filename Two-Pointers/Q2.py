"""Question 2 — Container With Most Water
Problem statement
You are given an integer array height of length n, where each element represents the height of a vertical line positioned at its corresponding index.

Select two distinct vertical lines that, together with the horizontal axis, form a container capable of retaining the maximum possible quantity of water.

Return the maximum area that can be contained between any two selected lines.

The container must remain upright; tilting is not permitted.
Example 1
Input:
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49

Example 2
Input:
height = [1, 1]

Output: 1

Constraints
- \(2 \leq n \leq 10^5\)
- \(0 \leq height[i] \leq 10^4\)
- The input array is not necessarily sorted.
- The original array must remain unmodified.

Expected complexity
Time: O(n)

Auxiliary space: O(1)

Function signature
def max_area(height: list[int]) -> int:
    ...

"""

