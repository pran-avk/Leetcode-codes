
class Solution(object):
    def longestConsecutive(self, nums):
        a = set(nums)
        count1 = 0
        for i in a:
            count = 1
            if i-1 not in a:
                while i + 1 in a:
                    count += 1
                    i += 1
                count1 = max(count, count1)
        return count1
