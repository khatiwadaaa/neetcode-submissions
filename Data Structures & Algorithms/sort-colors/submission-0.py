class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def merge(r,l):
            arr=[]
            i=0
            j=0
            while i<len(r) and j<len(l):
                if r[i]<l[j]:
                    arr.append(r[i])
                    i+=1
                else:
                    arr.append(l[j])
                    j+=1
            while i<len(r):
                arr.append(r[i])
                i+=1
            while j<len(l):
                arr.append(l[j])
                j+=1
            return arr
        def mergesort(nums):
            if len(nums)<=1:
                return nums
            mid=len(nums)//2
            left=nums[:mid]
            right=nums[mid:]
            left=mergesort(left)
            right=mergesort(right)

            return merge(left, right) 
        nums[:]=mergesort(nums)
        