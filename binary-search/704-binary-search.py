# LeetCode 704. Binary Search (NeetCode 150)
# https://leetcode.com/problems/binary-search/
# Difficulty: Easy
# Pattern: binary-search
# Time: O(log n)  Space: O(1)
# Insight:
#   - Why it works: the array is sorted, so comparing the middle element with the target
#     tells you which half can still contain it. Discard the other half. The invariant is that
#     if the target exists, it lies in nums[left..right].
#   - Vs the naive approach: a linear scan is O(n). Halving the range each step makes it
#     O(log n).
#   - `left <= right` keeps a one-element range (left == right) in play, so it still gets
#     checked.
#   - `mid + 1` and `mid - 1` (not `mid`) exclude the middle element, which has just been ruled
#     out. That guarantees the range shrinks every step, so the loop always ends.
#   - (left + right) // 2 is safe in Python because ints don't overflow. In Java or C++ use
#     left + (right - left) // 2.
#   - [PYTHONIC] left, right = 0, len(nums) - 1 sets both bounds in one line.
#   - [BUILT-IN] Alternative: bisect_left finds where the target would be inserted, then check
#     it is really there:
#         i = bisect_left(nums, target)
#         return i if i < len(nums) and nums[i] == target else -1
#     (from bisect import bisect_left)
# Interview Q&A:
#   Q: What are the complexities?
#   A: O(log n) time, since each step halves the range, and O(1) space for the iterative version.
#   Q: Why `left <= right` and not `left < right`?
#   A: With `<`, the loop would stop with one element left and never check it.
#   Q: Why mid + 1 and mid - 1 instead of mid?
#   A: nums[mid] was already compared and rejected. Keeping it in the range can loop forever
#      once left and right are adjacent.
#   Q: Can the midpoint calculation overflow?
#   A: In Java or C++, left + right can exceed the integer range, so use
#      left + (right - left) // 2. Python ints have no fixed size.
#   Q: What if there are duplicates and you want the first occurrence?
#   A: When you find the target, keep searching the left half (right = mid - 1) and remember the
#      match. This is what bisect_left does.
#   Q: What if the array isn't sorted?
#   A: Binary search doesn't apply. Scan linearly, or sort first at O(n log n).
#   Q: Recursive or iterative?
#   A: Iterative uses O(1) space. Recursive uses O(log n) stack frames.

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
