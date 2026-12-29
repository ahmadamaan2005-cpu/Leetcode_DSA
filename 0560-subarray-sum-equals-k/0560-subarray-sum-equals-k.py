class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefix_sum=0
        count=0
        freq=dict()
        freq[0]=1
        for i in range(len(nums)):
            prefix_sum+=nums[i]
            remove=prefix_sum-k
            count+=freq.get(remove,0)
            freq[prefix_sum]=freq.get(prefix_sum,0)+1
        return count
