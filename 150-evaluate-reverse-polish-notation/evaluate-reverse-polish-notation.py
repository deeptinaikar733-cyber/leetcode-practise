class Solution(object):
    def evalRPN(self, tokens):
        stack = []

        for i in tokens:
            if i == '+':
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)

            elif i == '-':
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)

            elif i == '*':
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)

            elif i == '/':
                b = stack.pop()
                a = stack.pop()

                result = abs(a) // abs(b)

                if (a < 0) != (b < 0):
                    result = -result

                stack.append(result)

            else:
                stack.append(int(i))

        return stack[-1]