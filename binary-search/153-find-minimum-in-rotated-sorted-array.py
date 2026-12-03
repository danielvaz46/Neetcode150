# LeetCode 153. Find Minimum in Rotated Sorted Array (NeetCode 150)
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
# Difficulty: Medium
# Pattern: binary-search
# Time: O(log n)  Space: O(1)
# Two versions below: Solution (compare with the last element) and SolutionFindDrop (find where
# the order breaks), kept for comparison; rename SolutionFindDrop to Solution to submit it.
# Insight:
#   - Why Solution works: a rotation splits the array into two sorted runs. Every element in the
#     right run, including the minimum at its start, is <= nums[-1]. Every element in the left run
#     is > nums[-1]. So `nums[i] <= nums[-1]` is False, ..., False, True, ..., True, and the
#     minimum is the first True. On True, record it and look further left (right = mid - 1). On
#     False, look right (left = mid + 1).
#   - Why nums[-1] and not nums[0] as the reference: it also works when the array isn't rotated.
#     Every element is then <= nums[-1], so the first True is index 0 and no special case is
#     needed.
#   - Why SolutionFindDrop works: the minimum sits right after the one place where the order
#     drops (nums[mid] > nums[mid + 1]). nums[mid] >= nums[0] means mid is in the left run, so
#     search right, otherwise search left. It needs extra guards: an early return for an
#     unrotated array, the mid + 1 bounds check, and a final `return -1` that is never reached.
#   - Vs the naive approach: min(nums) or a linear scan is O(n). Binary search halves the range
#     each step.
#   - The starting value `answer = right` in Solution is never returned: the last element
#     always satisfies `<= nums[-1]`, so answer is set before the loop ends.
#   - Elements are distinct (guaranteed). Duplicates break the argument, see the Q&A.
#   - [PYTHONIC] nums[-1] is the last element, and left, right = 0, len(nums) - 1 sets both
#     bounds in one line.
#   - [BUILT-IN] min(nums) is the one-liner, but O(n). bisect with a key finds the first True
#     in O(log n) (key needs Python 3.10+):
#         return nums[bisect_left(nums, True, key=lambda x: x <= nums[-1])]
#     (from bisect import bisect_left)
# Interview Q&A:
#   Q: Why compare with the last element?
#   A: The elements <= nums[-1] are exactly the right run, which starts at the minimum. That
#      comparison also holds when there is no rotation, so there is no special case.
#   Q: Why record the answer and go left when nums[mid] <= nums[-1]?
#   A: mid might be the minimum, or the minimum might be further left. Keep mid as the best so
#      far and keep searching left of it.
#   Q: What are the complexities?
#   A: O(log n) time and O(1) space.
#   Q: What if there are duplicates (LeetCode 154)?
#   A: If nums[mid] == nums[-1] you can't tell which run mid is in, so shrink right by one.
#      The worst case, e.g. all equal values, becomes O(n).
#   Q: How would you find the number of rotations?
#   A: It equals the index of the minimum, so return the index instead of the value.
#   Q: How does this help with Search in Rotated Sorted Array (LeetCode 33)?
#   A: Find the pivot with this search, then binary search the sorted run that could hold the
#      target. A single pass that checks which half is sorted also works.
#   Q: How does SolutionFindDrop tell which run mid is in?
#   A: It compares nums[mid] with nums[0]. If nums[mid] >= nums[0], mid is in the left run.

class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        answer = right
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] <= nums[-1]:
                answer = nums[mid]
                right = mid - 1
            else:
                left = mid + 1
        return answer


class SolutionFindDrop:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        if nums[0]<nums[-1] or left==right:
            return nums[0]
        while left <= right:
            mid = (left + right) // 2
            if mid + 1 < len(nums) and nums[mid] > nums[mid + 1]:
                return nums[mid + 1]
            elif nums[mid] >= nums[0]:
                left = mid + 1
            else:
                right = mid - 1
        return -1
