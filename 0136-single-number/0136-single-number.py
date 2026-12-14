class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq=dict()
        for num in nums:
           freq[num]=freq.get(num,0)+1
        for value, count in freq.items():
            if count==1:
                return value
        