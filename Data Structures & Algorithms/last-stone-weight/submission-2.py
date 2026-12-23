class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones=[-s for s in stones]
        heapq.heapify(stones)
        while len(stones)>1:
            x=-heapq.heappop(stones)
            y=-heapq.heappop(stones)
            if x!=y:
                if x>y:
                    new=x-y
                    heapq.heappush(stones,-new)
                else:
                    new=y-x
                    heapq.headpush(stones,-new)
        if stones:
            return -stones[0]
        return 0