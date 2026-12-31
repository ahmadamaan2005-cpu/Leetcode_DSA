class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
       
        seen=set()
        result=set()
        for i in range(len(nums)):
            seen=set()
            for j in range(i+1,len(nums)):
                third=-(nums[i]+nums[j])
                
                if third in seen:
                    triplet = tuple(sorted([nums[i], nums[j], third]))
                    result.add(triplet)

                seen.add(nums[j])

        return [list(triplet) for triplet in result]
        
      