class Solution(object):
    def firstMatchingIndex(self, s):
        n=len(s)-1
        for i in range((len(s)//2)+1):
            if s[i]==s[n-i]:
                return i
        return -1