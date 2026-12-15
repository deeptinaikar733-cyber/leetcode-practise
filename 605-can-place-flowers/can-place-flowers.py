class Solution(object):
    def canPlaceFlowers(self, a, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        if n==0:
            return True
        for i in range(len(a)):
            if a[i]==0:
                left=(i==0) or(a[i-1]==0)
                right=(i==len(a)-1) or (a[i+1]==0)
                if left and right:
                    a[i]=1
                    n-=1
                if n==0:
                    return True
        return False