# LeetCode 875. Koko Eating Bananas (NeetCode 150)
# https://leetcode.com/problems/koko-eating-bananas/
# Difficulty: Medium
# Pattern: binary-search
# Time: O(n log m)  Space: O(1)  (n piles, m = max(piles))
# Insight:
#   - Why it works: a faster speed never takes more hours, so "can finish within h hours" is
#     False for small k and True from some k onwards. The answer is the smallest k that works,
#     so binary search over the possible speeds (the answer space), not over an array. Each
#     step tests one speed with calculateHours.
#   - Bounds: k = 1 is the slowest legal speed. k = max(piles) finishes every pile in one hour,
#     which is the fastest anyone needs, so a larger speed can't help.
#   - When the speed works, record it and keep searching lower (right = mid - 1). When it
#     doesn't, search higher (left = mid + 1). When the loop ends, left is the smallest working
#     speed, so max_k just holds the same value.
#   - Vs the naive approach: trying k = 1, 2, 3, ... is O(m * n). Binary search needs only
#     O(log m) speeds, each costing O(n).
#   - [PYTHONIC] sum(...) over a generator replaces an accumulating loop (hours = 0, then
#     hours += ... for each pile) with one expression, and builds no intermediate list.
#   - [PYTHONIC] -(-pile // k) is a ceiling division with integers only, so there is no float
#     rounding to worry about.
#   - [BUILT-IN] Alternative: bisect over the range of speeds, with the feasibility test as the
#     key (key needs Python 3.10+):
#         return 1 + bisect_left(range(1, max(piles) + 1), True,
#                                key=lambda k: sum(-(-p // k) for p in piles) <= h)
#     (from bisect import bisect_left)
#   - [BUILT-IN] How bisect works: on a sorted sequence it binary-searches (O(log n)) for the
#     index where a value would be inserted to keep the order. It returns an index, not the item.
#         a = [1, 3, 3, 5]
#         bisect_left(a, 3)    -> 1   insert before the existing 3s (first index with a[i] >= 3)
#         bisect_right(a, 3)   -> 3   insert after the existing 3s (first index with a[i] > 3)
#         bisect_left(a, 4)    -> 3   4 isn't there, this is where it would go
#         bisect_left(a, 0)    -> 0   smaller than everything
#         bisect_left(a, 9)    -> 4   bigger than everything (len(a))
#     To tell whether the value is present, check a[i] == value, as in 704.
#     Here the "sorted" list is the feasibility of each speed, which goes False, False, ..., True:
#         speeds 1..5  ->  [False, False, True, True, True]
#         bisect_left(..., True) -> 2, the index of the first True, so the speed is 1 + 2 = 3
#     key= computes that feasibility on the fly, so the list is never built.
# Interview Q&A:
#   Q: What makes binary search valid here?
#   A: Monotonicity. If speed k finishes in h hours, any faster speed does too, so the speeds
#      split into "too slow" then "fast enough".
#   Q: Why is max(piles) the upper bound?
#   A: At that speed every pile takes one hour, giving len(piles) hours, which the problem
#      guarantees is at most h. Going faster can't save more time.
#   Q: Why `right = mid - 1` after a speed works?
#   A: You want the smallest working speed. Keep mid as the best so far and look lower.
#   Q: Can the lower bound be tightened?
#   A: Yes, to ceil(sum(piles) / h), since a slower speed can't clear all the bananas in time.
#      It doesn't change the big-O.
#   Q: What are the complexities?
#   A: O(n log m) time, since each of the O(log m) tests scans all n piles, and O(1) space.
#   Q: Which other problems use binary search on the answer?
#   A: Capacity to Ship Packages Within D Days (1011), Split Array Largest Sum (410) and Minimum
#      Time to Complete Trips (2187).

import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        max_k = 1
        while left <= right:
            mid = (left + right) // 2
            mid_h = self.calculateHours(piles, mid)
            if mid_h <= h:
                max_k = mid
                right = mid - 1
            else:
                left = mid + 1
        return max_k


    def calculateHours(self, piles: List[int], k: int) -> int:
        return sum(math.ceil(pile/k) for pile in piles)
