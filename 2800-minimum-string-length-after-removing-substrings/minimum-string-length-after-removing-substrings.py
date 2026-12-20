class Solution(object):
    def minLength(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=[]
        for i in s:
            if l and (l[-1]+i=='AB' or l[-1]+i=='CD'):
                l.pop()
            else:
                l.append(i)
        return len(l)
        