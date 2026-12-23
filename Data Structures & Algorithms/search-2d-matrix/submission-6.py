class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top=0
        bottom=len(matrix)-1
        while top<=bottom:
            mid=(top+bottom)//2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                break
            elif matrix[mid][0]<target:
                top=mid+1
            else:
                bottom=mid-1


        middle=mid
        top=0
        bottom=len(matrix[mid])-1
        while top<=bottom:
            mid=(top+bottom)//2
            if target==matrix[middle][mid]:
                return True
            elif target>matrix[middle][mid]:
                top=mid+1
            else:
                bottom=bottom-1
        return False 