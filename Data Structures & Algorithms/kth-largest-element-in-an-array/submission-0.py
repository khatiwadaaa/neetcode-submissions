class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums=[-k for k in nums]
        heapq.heapify(nums)
        while k>0:
            s=heapq.heappop(nums)
            k-=1
        return -s