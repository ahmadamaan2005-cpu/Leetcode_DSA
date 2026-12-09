class Solution(object):
    def check(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        dec=0
        if nums[-1]>nums[0]:
            dec+=1
        for i in range(0,len(nums)-1):
            if(nums[i]>nums[i+1]):
               dec=dec+1

        if dec==0 or dec==1:
            return True
        else:
            return False