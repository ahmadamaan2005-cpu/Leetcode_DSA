class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        new_arr=[0]*len(nums)
        pos=0
        for i in range(0,len(nums)):
            if(nums[i]>0 and pos<=len(nums)):
                new_arr[pos]=nums[i]
                pos+=2
        pos=1
        for i in range(0,len(nums)):
            if(nums[i]<0 and pos<=len(nums)):
                new_arr[pos]=nums[i]
                pos+=2

        return new_arr