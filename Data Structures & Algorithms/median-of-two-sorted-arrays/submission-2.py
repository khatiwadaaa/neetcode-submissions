class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1
        l,r=0,len(nums1)
        while l<=r:
            mid1=(l+r)//2
            mid2=(len(nums1)+len(nums2)+1)//2 -mid1
            maxLeft1  = float('-inf') if mid1 == 0 else nums1[mid1 - 1]
            minRight1 = float('inf')  if mid1 == len(nums1) else nums1[mid1]
            maxLeft2  = float('-inf') if mid2 == 0 else nums2[mid2 - 1]
            minRight2 = float('inf')  if mid2 == len(nums2) else nums2[mid2]
            if maxLeft1<=minRight2 and maxLeft2<=minRight1:
                if (len(nums1)+len(nums2))%2==0:
                    return((max(maxLeft1,maxLeft2)+min(minRight1,minRight2))/2)
                else:
                    return(float(max(maxLeft1,maxLeft2)))
            elif maxLeft1>minRight2:
                r=mid1-1
            else:
                l=mid1+1