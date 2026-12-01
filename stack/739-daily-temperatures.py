# LeetCode 739. Daily Temperatures (NeetCode 150)
# https://leetcode.com/problems/daily-temperatures/
# Difficulty: Medium
# Pattern: stack
# Time: O(n)  Space: O(n)
# Insight:
#   - Why it works: the stack holds the indices of days still waiting for a warmer day. When
#     today is warmer than the day on top, that day has found its answer (i - head_i), so pop
#     it and repeat. Then push today. Temperatures on the stack never increase from bottom to
#     top (a monotonic stack), so the next warmer day always resolves the most recent days first.
#   - Why O(n) despite the while inside the for: each index is pushed once and popped at most
#     once.
#   - Vs the naive approach: scanning forward from every day for a warmer one is O(n^2).
#   - The stack stores indices, not temperatures, because the answer is a distance
#     (i - head_i). The temperature is recovered with temperatures[index].
#   - Days that never get a warmer day stay on the stack and keep the 0 they were initialised
#     with.
#   - The comparison is strict (<), so an equal temperature isn't "warmer" and stays waiting.
#   - [PYTHONIC] `while stack and ...` uses an empty list being falsy as the guard.
#   - [PYTHONIC] [0] * len(temperatures) pre-fills the answers, so unresolved days need no
#     extra handling.
# Interview Q&A:
#   Q: Why a monotonic stack?
#   A: It keeps only the days still waiting for a warmer day, ordered so that a warmer day
#      resolves the top entries first. Nothing is re-scanned.
#   Q: The inner loop could run many times. Why is the total O(n)?
#   A: Every index is pushed once and popped at most once, so there are at most 2n stack
#      operations in total.
#   Q: Why store indices instead of temperatures?
#   A: The answer is a number of days, i - head_i, so the position is needed. The temperature
#      is one lookup away.
#   Q: What about equal temperatures?
#   A: Equal isn't warmer, so with a strict < comparison those days stay on the stack.
#   Q: Is there an approach without a stack?
#   A: Yes. Scan right to left and, for each day, jump ahead using the answers already
#      computed for later days. It is also O(n).
#   Q: Which other problems use this pattern?
#   A: Next Greater Element (496, 503) and Largest Rectangle in Histogram (84).

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]]< temp:
                head_i = stack.pop()
                res[head_i] = i - head_i
            stack.append(i)
        return res
