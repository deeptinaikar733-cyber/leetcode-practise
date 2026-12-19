class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        l=[]
        for i in s:
            if len(l)!=0 and i==l[-1]:
                l.pop()
            else :
                l.append(i)
        return "".join(l)
        