class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n=len(nums1)
        m=len(nums2)
        mid=(m+n)/2
        k=0
        l=0
        count=0
        last=0
        curr=0
        while count<=mid:
            last=curr
            if k<n and (l>=m or nums1[k]<nums2[l]):
                curr=nums1[k]
                k+=1
            else:
                curr=nums2[l]
                l+=1
            count+=1

        if (m+n)%2==1:
            return (float(curr))
        else:
            return (float((last+curr)/2))