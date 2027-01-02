class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        prev,s=0,0
        nums.sort()
        result=[]
        for i in range(len(nums)):
            if i>0 and prev==nums[i]:
                continue
            j=i+1
            k=len(nums)-1
            while(j<k):
                prev=nums[i]
                s=s+nums[i]+nums[j]+nums[k]
                if(s==0):
                    result.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                    while j<k and nums[j]==nums[j-1]:
                        j+=1
                    while j<k and nums[k]==nums[k+1]:
                        k-=1
                elif s<0:
                    j+=1
                else:
                    k-=1
                s=0
        return result


        