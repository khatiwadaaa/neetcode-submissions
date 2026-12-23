class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
        q=deque()
        q.append([nums[0],0])
        count=1
        v=set()
        while q:
            for i in range(len(q)):
                s=q.popleft()
                if s[0]+s[1]>=len(nums)-1:
                    return count
                i=s[1]
                j=i+1
                while j<=s[0]+i:
                    if j not in v:
                        q.append([nums[j],j])
                        v.add(j)
                    j+=1
            count+=1