class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        nums.sort()
        result=set()
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                seen=set()
                for k in range(j+1,len(nums)):
                        fourth=target-(nums[i]+nums[j]+nums[k])
                        if fourth in seen:
                            quadruplet=tuple(sorted([nums[i],nums[j],nums[k],fourth]))
                            result.add(quadruplet)
                        seen.add(nums[k])
        return [list(quadruplet) for quadruplet in result]