class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        if len(asteroids)==0 or len(asteroids)==1:
            return asteroids
        l=0
        r=1
        
        while r<len(asteroids):
            if (asteroids[l]>0 and asteroids[r]>0) or (asteroids[l]<0 and asteroids[r]<0) or (asteroids[l]<0 and asteroids[r]>0):
                l+=1
                r+=1
            elif (asteroids[l]>0 and asteroids[r]<0):
                if abs(asteroids[l])>abs(asteroids[r]):
                    asteroids.pop(r)

                    
                elif abs(asteroids[l])<abs(asteroids[r]):
                    asteroids.pop(l)
                else:
                    asteroids.pop(r)
                    asteroids.pop(l)
                if l>0:
                    l-=1
                    r-=1
        return asteroids
