class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxi=float('-inf')
        s=0

        for n in nums:
            s+=n
            maxi=max(maxi,s)
            if s<0:
                s=0
        return maxi