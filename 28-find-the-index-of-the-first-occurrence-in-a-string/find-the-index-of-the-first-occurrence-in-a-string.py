class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        print(len(haystack))
        print(len(needle))
        for i in range(len(haystack)-len(needle)+1):
            j=0
            while j<len(needle):
                if haystack[i+j]!=needle[j]:
                    break
                j+=1
            if j==len(needle):
                return i
        return -1