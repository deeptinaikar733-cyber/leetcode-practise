class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        pre=[0 for i in range(len(nums))]
        sum=0
        for i in range(len(nums)):
            sum=sum+nums[i]
            pre[i]=sum
        return pre