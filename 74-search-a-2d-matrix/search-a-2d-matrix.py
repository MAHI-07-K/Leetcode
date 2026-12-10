class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        l_row,r_row=0,len(matrix)-1
        prob_row=0
        while l_row<=r_row:
            # print(matrix[mid_row][0],l_row,r_row)
            # print("loop1")
            mid_row=((r_row-l_row)//2)+l_row
            if matrix[mid_row][0]>target:
                r_row=mid_row-1
            else:
                prob_row=mid_row
                l_row=mid_row+1
            
        # print(l_row,r_row)
        l_col,r_col=0,len(matrix[0])-1
        mid_col=((r_col-l_col)//2)+l_col
        while(l_col<r_col):
            # print("loop2")
            if matrix[prob_row][mid_col]==target:
                return True
            elif matrix[prob_row][mid_col]<target:
                l_col=mid_col+1
            else:
                r_col=mid_col-1
            mid_col=((r_col-l_col)//2)+l_col
        mid_col=((r_col-l_col)//2)+l_col
        return matrix[prob_row][mid_col]==target