class Solution(object):
    def decodeString(self, s):
        stack = []
        current = ""
        num = 0

        for i in s:
            if i.isdigit():
                num = num * 10 + int(i)

            elif i == '[':
                stack.append((current, num))
                current = ""
                num = 0

            elif i == ']':
                prev, count = stack.pop()
                current = prev + current * count

            else:
                current += i

        return current