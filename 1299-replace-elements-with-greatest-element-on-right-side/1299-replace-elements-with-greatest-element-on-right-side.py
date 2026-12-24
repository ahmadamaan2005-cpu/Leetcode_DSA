class Solution(object):
    def replaceElements(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        maxi_=-1
        for i in range(len(arr)-1,-1,-1):
            current=arr[i]
            arr[i]=maxi_
            
            maxi_=max(current,maxi_)
        return arr