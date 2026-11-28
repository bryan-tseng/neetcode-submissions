class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if matrix[0][0] > target or target > matrix[-1][-1]:
            return False
        left = 0
        right = len(matrix) * len(matrix[0]) - 1
        while left <= right:
            mid_row = (left + right) // 2 // len(matrix[0])
            mid_col = (left + right) // 2 % len(matrix[0])
            if matrix[mid_row][mid_col] == target:
                return True
            elif matrix[mid_row][mid_col] > target:
                right = mid_row * len(matrix[0]) + mid_col - 1
            else:
                left = mid_row * len(matrix[0]) + mid_col + 1
        return False