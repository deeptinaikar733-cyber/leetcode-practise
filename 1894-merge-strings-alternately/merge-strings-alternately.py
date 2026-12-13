class Solution(object):
    def mergeAlternately(self, a,b):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        c=""
        i=0
        j=0
        pick=0
        while i<=len(a)-1 and j<=len(b)-1:
            if pick==0:
                c=c+a[i]
                i=i+1
                pick=1
            else:
                c=c+b[j]
                j=j+1
                pick=0
        while i<=len(a)-1:
            c=c+a[i]
            i=i+1
        while j<=len(b)-1:
            c=c+b[j]
            j=j+1
        return c