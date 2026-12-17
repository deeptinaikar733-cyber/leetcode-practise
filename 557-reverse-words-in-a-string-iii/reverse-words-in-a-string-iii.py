class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=list(s)
        left=0
        for right in range(len(s)+1):
            if right==len(s) or s[right]==" ":
                start=left
                end=right-1
                while start < end:
                    s[start],s[end]=s[end],s[start]
                    start+=1
                    end-=1
                left=right+1
        return "".join(s)
        