class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq=dict()
        for n in nums:
            freq[n]=freq.get(n,0)+1
        for keys in freq.keys():
            if freq[keys]>len(nums)/2:
                return keys