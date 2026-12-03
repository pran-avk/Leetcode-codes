class Solution(object):
    def maxSubArray(self, nums):
        max_s=nums[0]
        sub=nums[0]
        for i in range(1,len(nums)):
            max_s=max(nums[i],max_s+nums[i])
            sub=max(sub,max_s)
        return sub