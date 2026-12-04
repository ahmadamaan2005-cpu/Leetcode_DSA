class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        hash_map=dict()
        for i in range(0,len(nums)):
            remain=target-nums[i]
            if remain not in hash_map:
                 hash_map[nums[i]]=hash_map.get(nums[i],i)
            else:
                 return [hash_map[remain],i]
            
            
        
        