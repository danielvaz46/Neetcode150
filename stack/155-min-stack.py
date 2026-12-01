# LeetCode 155. Min Stack (NeetCode 150)
# https://leetcode.com/problems/min-stack/
# Difficulty: Medium
# Pattern: stack
# Time: O(1) per operation  Space: O(n)
# Insight:
#   - Why it works: min_stack[i] is the minimum of stack[0..i]. Push and pop move both stacks
#     together, so the top of min_stack is always the current minimum, and after a pop the
#     previous minimum is already sitting there. No rescanning is needed.
#   - Vs the naive approach: computing min(stack) in getMin is O(n). Keeping a single min
#     variable fails on pop, because once the minimum is removed there is no way to know the
#     next smallest without rescanning.
#   - Two stacks of equal size, so space is O(n).
#   - [PYTHONIC] A plain list is a stack: append, pop and [-1] (the top) are all O(1), and
#     `if self.min_stack` tests that it is non-empty.
#   - [PYTHONIC] Alternative: one stack of (value, minimum so far) pairs, so pushes and pops
#     can't get out of step:
#         current_min = min(val, self.stack[-1][1]) if self.stack else val
#         self.stack.append((val, current_min))
#   - [BUILT-IN] min(self.stack) is the one-line getMin, but it is O(n) per call.
# Interview Q&A:
#   Q: Why does the second stack stay correct after pops?
#   A: Both stacks are pushed and popped together, and each min_stack entry is the minimum of
#      everything at or below it, so removing the top reveals the previous minimum.
#   Q: Why not keep one min variable?
#   A: When the minimum is popped, the next minimum is unknown without scanning the stack.
#   Q: Can the extra space be reduced?
#   A: Yes: push to min_stack only when val <= the current minimum, and pop it only when the
#      popped value equals its top. Using <= (not <) keeps duplicates of the minimum correct.
#      Worst case is still O(n), e.g. a strictly decreasing sequence.
#   Q: How would you add getMax?
#   A: Keep a second parallel stack of running maxima, handled the same way.
#   Q: What are the complexities?
#   A: O(1) time for push, pop, top and getMin, and O(n) space for the two stacks.
#   Q: What about pop or top on an empty stack?
#   A: The problem guarantees it never happens. Otherwise the list raises IndexError, and in
#      real code you would raise a clearer error.

class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.min_stack:
            self.min_stack.append(min(val, self.min_stack[-1]))
        else:
            self.min_stack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]
