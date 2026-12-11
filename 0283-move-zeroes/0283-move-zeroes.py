class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        left=0
        for right in range(0,len(nums)):
            if(nums[right]!=0):
              self.swap(nums,left,right)
              left+=1

    def swap(self,nums,left,right):
        nums[left],nums[right]=nums[right],nums[left]
        