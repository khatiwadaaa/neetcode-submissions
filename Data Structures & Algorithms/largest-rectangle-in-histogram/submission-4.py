class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack=[]
        stack.append([0,heights[0]])
        area=heights[0]
        for i in range(1,len(heights)):
            if heights[i]<stack[-1][1]:
                while stack and stack[-1][1]>heights[i]:
                    if area<(i-stack[-1][0])*stack[-1][1]:
                        area=(i-stack[-1][0])*stack[-1][1]
                    s=stack.pop()
                    index=s[0]
                stack.append([index,heights[i]])
        
            else:
                stack.append([i,heights[i]])
    
        for i in stack:
            if i[1]*(len(heights)-i[0])>area:
                area=i[1]*(len(heights)-i[0])
        return area       