class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # We have to essentially check three cases for both rows, and elements in rows
        # For rows:
            # 1. target <= matrix[row][-1] && target >= matrix[row][0] target in row
            # 2. target < matrix[row][0] target in lesser row
            # 3. target > matrix[row][-1] target in greater row
        # for columns: 
            # normal binary search. 
        row_low, row_high = 0, len(matrix) - 1
        while(row_low <= row_high):
            row_mid = (row_high + row_low) // 2
            if(target <= matrix[row_mid][-1] and target >= matrix[row_mid][0]):
                low, high = 0, len(matrix[row_mid]) - 1
                while(low <= high):
                    mid = (low + high) // 2
                    if(matrix[row_mid][mid] == target):
                        return True
                    elif(matrix[row_mid][mid] > target):
                        high = mid -1
                    else:
                        low = mid + 1
                return False
            elif(target < matrix[row_mid][0]):
                row_high = row_mid - 1
            else:
                row_low = row_mid + 1
        return False