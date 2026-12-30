class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        freq=dict()
        n=len(nums)
        result=[]
        for i in nums:
            freq[i]=freq.get(i,0)+1
        
        for el,fr in freq.items():
            if fr > n/3:
                result.append(el)
        return result
        