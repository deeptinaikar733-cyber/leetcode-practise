class Solution(object):
    def minRemoveToMakeValid(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=[]
        open=[]
        for i in s:
            if i=='(':
                open.append(len(l))
                l.append(i)
            elif i==')':
                if open:
                    open.pop()
                    l.append(i)
            else:
                l.append(i)
        for i in reversed(open):
            l.pop(i)
        return "".join(l)
        