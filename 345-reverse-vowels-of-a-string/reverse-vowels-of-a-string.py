class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=list(s)
        i=0
        j=len(s)-1
        vowels="AEIOUaeiou"
        while i<j:
            while(i<=len(s)-1):
                if s[i] in vowels:
                    break
                i+=1
            while j>=0:
                if s[j] in vowels:
                    break
                j-=1  

            if i<j:
                x=s[i]
                s[i]=s[j]
                s[j]=x
                i+=1
                j-=1
            
        return "".join(s)


                 