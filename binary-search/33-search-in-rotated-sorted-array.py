# LeetCode 33. Search in Rotated Sorted Array (NeetCode 150)
# https://leetcode.com/problems/search-in-rotated-sorted-array/
# Difficulty: Medium
# Pattern: binary-search
# Time: O(log n)  Space: O(1)
# Insight:
#   - Why it works: a rotation splits the array into two sorted runs, and the target can only be
#     in one of them. First find where the right run starts (beg, the minimum) with the search
#     from 153: the first index where nums[i] <= nums[-1]. Then pick the run by comparing the
#     target with nums[-1]: target <= nums[-1] means it is in the right run [beg, n - 1],
#     otherwise it is in the left run [0, beg - 1]. Run a plain binary search (704) on that run.
#   - Vs the naive approach: a linear scan is O(n). Two binary searches are O(log n) + O(log n).
#   - Unrotated array: beg is 0, so the left run [0, -1] is empty. A target bigger than
#     nums[-1] gets an empty range and returns -1, which is correct, and anything else searches
#     the whole array. No special case is needed.
#   - The starting value `beg = -1` is never used: the last element always satisfies
#     `<= nums[-1]`, so beg is set before the first loop ends.
#   - The second loop is exactly 704, only the bounds differ, so it could be pulled out into a
#     helper like in 74.
#   - Elements are distinct (guaranteed). With duplicates (LeetCode 81) the first search can't
#     tell which run mid is in, see the Q&A.
#   - [PYTHONIC] left, right = beg, len(nums) - 1 sets both bounds in one line, and nums[-1] is
#     the last element.
#   - [BUILT-IN] Alternative: bisect_left takes lo and hi, so the second search needs no loop
#     (hi is exclusive):
#         lo, hi = (beg, len(nums)) if target <= nums[-1] else (0, beg)
#         i = bisect_left(nums, target, lo, hi)
#         return i if i < hi and nums[i] == target else -1
#     (from bisect import bisect_left)
#     The first search can use bisect too, see 153.
# Interview Q&A:
#   Q: Why compare the target with nums[-1]?
#   A: Everything in the right run is <= nums[-1] and everything in the left run is greater, so
#      the comparison names the run the target must be in. It also works with no rotation.
#   Q: What are the complexities?
#   A: O(log n) time (two binary searches) and O(1) space.
#   Q: Can it be done in one pass?
#   A: Yes. At each mid, one of the halves [left, mid] or [mid, right] is sorted (check
#      nums[left] <= nums[mid]). If the target falls inside the sorted half's range, go there,
#      otherwise go to the other half.
#   Q: What if there are duplicates (LeetCode 81)?
#   A: If nums[left] == nums[mid] == nums[right] you can't tell which half is sorted, so shrink
#      both ends by one. The worst case, e.g. all equal values, becomes O(n).
#   Q: Why is the pivot search needed at all?
#   A: A plain binary search needs the whole range sorted. Finding the pivot gives a sorted run
#      to search, and the target's comparison with nums[-1] picks which one.
#   Q: What if the array isn't rotated?
#   A: beg is 0. Targets <= nums[-1] search the whole array and bigger targets get an empty
#      range, so the result is still correct.

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        beg = -1
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] <= nums[-1]:
                beg = mid
                right = mid - 1
            else:
                left = mid + 1
        if target <= nums[-1]:
            left, right = beg, len(nums) - 1
        else:
            left, right = 0, beg - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
