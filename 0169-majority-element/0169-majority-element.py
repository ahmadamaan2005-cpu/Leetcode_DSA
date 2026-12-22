class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count=0
        el=0
        for n in nums:
            if count==0:
                el=n
                count=1
            elif n==el:
                count+=1
            else:
                count-=1
        cnt=0
        for n in nums:
            if n==el:
                cnt+=1
        if cnt>len(nums)/2:
            return el
        else:
            return -1
        
