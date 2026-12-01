# LeetCode 20. Valid Parentheses (NeetCode 150)
# https://leetcode.com/problems/valid-parentheses/
# Difficulty: Easy
# Pattern: stack
# Time: O(n)  Space: O(n)
# Insight:
#   - Why it works: a closing bracket must match the most recent bracket that is still open,
#     which is last in, first out. Push every opener; on a closer, pop the top and check
#     that it is the matching opener. At the end the stack must be empty, otherwise some
#     opener was never closed.
#   - Vs the naive approach: repeatedly deleting "()", "[]" and "{}" from the string until
#     nothing changes is O(n^2), since each pass is O(n) and there can be n / 2 passes.
#   - The dict maps each closer to its opener, so matching is a lookup instead of an
#     if/elif chain over three bracket types. `char in opener_for` also tells closers apart
#     from openers.
#   - `not stack or stack.pop() != ...` guards the pop: an empty stack on a closer means an
#     unmatched closer, and popping it would raise IndexError. Short-circuiting means the pop
#     only runs when the stack is non-empty.
#   - [PYTHONIC] `return not stack` works because an empty list is falsy.
#   - [PYTHONIC] A plain list is a stack: append and pop at the end are both O(1).
#   - [BUILT-IN] Alternative: the delete-pairs loop in a few lines (O(n^2), so too slow for
#     large inputs):
#         while "()" in s or "[]" in s or "{}" in s:
#             s = s.replace("()", "").replace("[]", "").replace("{}", "")
#         return s == ""
# Interview Q&A:
#   Q: Why a stack?
#   A: Brackets close in reverse order of opening, so each closer must match the most recent
#      unclosed opener. That is last in, first out.
#   Q: What are the complexities?
#   A: O(n) time. Space is O(n) in the worst case, e.g. a string of only openers.
#   Q: Why check `not stack` before popping?
#   A: A closer with nothing open is invalid, and popping an empty list raises IndexError.
#   Q: Why return `not stack` and not True?
#   A: Leftover openers such as "((" are never closed, so the string would be invalid.
#   Q: Are there cheap early rejections?
#   A: An odd length can't be valid, and neither can a string starting with a closer. They
#      are optional shortcuts and don't change the big-O.
#   Q: What if there is only one bracket type?
#   A: A counter is enough: add 1 for "(", subtract 1 for ")", fail if it goes negative, and
#      require 0 at the end. That is O(1) space.
#   Q: How would you find which brackets to remove (LeetCode 1249)?
#   A: Push indices instead of characters. Unmatched closers and indices left on the stack at
#      the end are the ones to remove.

class Solution:
    def isValid(self, s: str) -> bool:
        opener_for = {")": "(", "]": "[", "}": "{"}
        stack = []

        for char in s:
            if char in opener_for:
                if not stack or stack.pop() != opener_for[char]:
                    return False
            else:
                stack.append(char)

        return not stack
