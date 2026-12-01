# LeetCode 74. Search a 2D Matrix (NeetCode 150)
# https://leetcode.com/problems/search-a-2d-matrix/
# Difficulty: Medium
# Pattern: binary-search
# Time: O(log m + log n)  Space: O(1)  (m rows, n columns)
# Insight:
#   - Why it works: each row is sorted and each row starts after the previous one ends, so the
#     rows' [first, last] ranges don't overlap and at most one row can hold the target. Binary
#     search over the rows, comparing the target with matrix[mid][0] and matrix[mid][-1], to
#     find that row. Then binary search inside it (704).
#   - Vs the naive approach: scanning every cell is O(m * n). Two binary searches are
#     O(log m + log n), which is O(log(m * n)).
#   - `matrix[mid][0] <= target <= matrix[mid][-1]` is inclusive on both ends because the
#     target can equal a row's first or last element. If it isn't inside the range, the
#     `elif` decides which way to go: the target is bigger than this row's last element, so
#     search the rows below, otherwise the rows above.
#   - Passing matrix[mid] to search() passes a reference to the row, not a copy.
#   - [PYTHONIC] Chained comparison a <= x <= b replaces `a <= x and x <= b`.
#   - [PYTHONIC] [-1] is the last element of a row.
#   - [PYTHONIC] Alternative: one binary search over the matrix as if it were a flat sorted
#     list of m * n values. Position k is row k // n, column k % n, and divmod gives both:
#         row, col = divmod(mid, n)
#         value = matrix[row][col]
#   - [BUILT-IN] Alternative: bisect finds the row, then the position in it (the key argument
#     needs Python 3.10+):
#         i = bisect_right(matrix, target, key=lambda row: row[0]) - 1
#         if i < 0: return False
#         j = bisect_left(matrix[i], target)
#         return j < len(matrix[i]) and matrix[i][j] == target
#     (from bisect import bisect_left, bisect_right)
# Interview Q&A:
#   Q: What are the complexities?
#   A: O(log m + log n) = O(log(m * n)) time and O(1) space.
#   Q: Why can at most one row contain the target?
#   A: Each row's first value is greater than the previous row's last value, so the rows cover
#      separate, non-overlapping ranges.
#   Q: Can it be done with a single binary search?
#   A: Yes. Treat the matrix as a flat sorted array of m * n values and map an index k to
#      row k // n and column k % n.
#   Q: What if rows and columns are each sorted, but rows aren't chained (LeetCode 240)?
#   A: The non-overlap argument fails. Binary search each row (O(m log n)) or start at the
#      top-right corner and step left or down (O(m + n)).
#   Q: What about an empty matrix?
#   A: The constraints guarantee at least one row and column. Otherwise add a guard such as
#      `if not matrix or not matrix[0]: return False`.

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        up, down = 0, len(matrix) - 1
        while up <= down:
            mid = (up + down) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                return self.search(matrix[mid], target)
            elif matrix[mid][0] < target:
                up = mid + 1
            else:
                down = mid - 1
        return False

    def search(self, nums: List[int], target: int) -> bool:
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return True
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
