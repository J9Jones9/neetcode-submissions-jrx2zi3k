class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        left_row = 0
        right_row = len(matrix) - 1
        row = None

        # finding the ocorrect row 
        while left_row <= right_row: 
            mid_row = left_row + ((right_row - left_row) // 2)
            if target >= matrix[mid_row][0] and target <= matrix[mid_row][-1]:
                row = mid_row
                break

            elif target < matrix[mid_row][0]:
                right_row = mid_row - 1
            else:
                left_row = mid_row + 1

        if row == None:
            return False
        # row search 
        l , r = 0, len(matrix[row]) - 1

        while l <= r:

            mid = l + ((r-l) // 2)

            if target == matrix[row][mid]:
                return True
            elif target <= matrix[row][mid]:
                r = mid - 1 
            else:
                l = mid + 1 

        
        return False 


