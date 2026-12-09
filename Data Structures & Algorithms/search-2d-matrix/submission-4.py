class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        #binary search 1
        L, R = 0, len(matrix) - 1

        low, high = 0, len(matrix[0]) - 1
    
        while L <= R:
            mid = (L + R) // 2

            
            if target >  matrix[mid][high]:
                L = mid + 1
            elif target < matrix[mid][low]:

                R = mid - 1
            else:

                break
        else:
            return False

        #binary search 2
        L, R = 0, len(matrix[mid]) - 1

        while L <= R:
            middle = (L + R) // 2

            if target > matrix[mid][middle]:
                L = middle + 1
            elif target < matrix[mid][middle]:
                R = middle - 1
            else:
                return True
        return False
