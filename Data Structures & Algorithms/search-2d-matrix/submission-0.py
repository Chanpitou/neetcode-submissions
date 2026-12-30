class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        bot, top = 0, m-1
        while bot <= top:
            row = bot + (top - bot) // 2
            if target > matrix[row][-1]:
                bot = row + 1
            elif target  < matrix[row][0] :
                top = row - 1
            else:
                break
        
        l, r = 0, n-1
        while l <= r:
            mid = l + (r-l) // 2
            if matrix[row][mid] == target:
                return True
            elif target > matrix[row][mid]:
                l = mid + 1
            else:
                r = mid - 1
        return False