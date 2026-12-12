class Solution(object):
    def maxSubarraySumCircular(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total=sum(nums)
        cur_max=0
        mx_sm=nums[0]
        cur_min=0
        mn_sm=nums[0]
        for num in nums:
            cur_max=max(num, cur_max+num)
            mx_sm=max(mx_sm, cur_max)
            cur_min=min(num, cur_min+num)

            mn_sm=min(mn_sm, cur_min)
        if mx_sm<0:
           return mx_sm
        return max(mx_sm, total-mn_sm)
            