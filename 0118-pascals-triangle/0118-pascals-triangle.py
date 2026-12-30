class Solution(object):
    def generate(self, numRows):
        """
        :type numRows: int
        :rtype: List[List[int]]
        """
        current_row=[]
        prev_row=[]
        result=[]
        for i in range(numRows):
           current_row=[]
           for j in range(i+1):
                if j==0 or j==i:
                    current_row.append(1)
                else:
                    current_row.append(prev_row[j-1]+prev_row[j])
           result.append(current_row)
           prev_row=current_row
       
        return result
           