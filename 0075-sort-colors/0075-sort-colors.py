class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        count_zeros=0
        count_ones=0
        count_twos=0
        index=0
        for i in nums:
            if i==0:
                count_zeros+=1
            elif i==1:
                count_ones+=1
            else:
                count_twos+=1
        for i in range(count_zeros):
            nums[index]=0
            index+=1
        for i in range(count_ones):
            nums[index]=1
            index+=1
        for i in range(count_twos):
            nums[index]=2
            index+=1