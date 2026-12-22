class Solution(object):
    def scoreOfParentheses(self, s):
        stack = [0]

        for i in s:
            if i == '(':
                stack.append(0)

            else:
                x = stack.pop()

                if x == 0:
                    score = 1
                else:
                    score = 2 * x

                stack[-1] += score

        return stack[-1]