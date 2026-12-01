# LeetCode 150. Evaluate Reverse Polish Notation (NeetCode 150)
# https://leetcode.com/problems/evaluate-reverse-polish-notation/
# Difficulty: Medium
# Pattern: stack
# Time: O(n)  Space: O(n)
# Insight:
#   - Why it works: in reverse Polish notation every operator comes after its two operands, so
#     the order of evaluation is fixed by position, with no precedence rules or parentheses.
#     Push numbers on a stack. On an operator, pop the two most recent values, apply it and
#     push the result. The single value left at the end is the answer.
#   - Pop order matters: the first pop is the right operand (second), the next is the left
#     (first). It makes no difference for + and *, but it does for - and /.
#   - Division must truncate toward zero. int(first / second) does that. first // second
#     floors instead, which differs for negative results: -7 // 2 is -4, int(-7 / 2) is -3.
#   - Tokens are whole strings, so "-11" is a number and only "-" is the minus operator. The
#     `token in operators` check compares the full token.
#   - [PYTHONIC] match/case (Python 3.10+) replaces an if/elif chain on the operator.
#   - [BUILT-IN] Alternative: a dict of functions from the operator module replaces the match
#     block (and the operators tuple):
#         ops = {"+": add, "-": sub, "*": mul, "/": lambda a, b: int(a / b)}
#         stack.append(ops[token](first, second))
#     (from operator import add, sub, mul)
# Interview Q&A:
#   Q: Why is a stack the right structure?
#   A: Each operator applies to the two most recent values, which is last in, first out.
#   Q: Why pop `second` before `first`?
#   A: The top of the stack is the right operand. Swapping them gives the wrong answer for
#      subtraction and division.
#   Q: How should division behave?
#   A: It truncates toward zero, so use int(a / b), not //, which floors for negative results.
#   Q: Is there a precision risk with float division?
#   A: Not within the problem's 32-bit range. For arbitrarily large integers, divide the
#      absolute values with // and apply the sign afterwards.
#   Q: What are the complexities?
#   A: O(n) time, since each token is handled once, and O(n) space for the stack.
#   Q: How does this differ from evaluating infix?
#   A: Infix needs precedence and parentheses. RPN needs neither. The shunting-yard algorithm
#      converts infix to RPN.

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ("+", "-", "*", "/")
        for token in tokens:
            if token in operators:
                second = stack.pop()
                first = stack.pop()
                match token:
                    case "+":
                        stack.append(first + second)
                    case "-":
                        stack.append(first - second)
                    case "*":
                        stack.append(first * second)
                    case "/":
                        stack.append(int(first / second))
            else:
                stack.append(int(token))
        return stack[-1]
