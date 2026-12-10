class Solution(object):
    def maxSubArray(self, nums):
        max_value=nums[0]
        max_result=nums[0]
        for i in range(1,len(nums)):
            max_value=max(nums[i],nums[i]+max_value)
            max_result=max(max_result,max_value)
        return max_result
        