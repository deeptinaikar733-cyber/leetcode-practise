class Solution(object):
    def makeGood(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=[]
        for i in s:
            if l and l[-1]!=i and l[-1].lower()==i.lower():
                l.pop()
            else:
                l.append(i)

        return "".join(l)

        