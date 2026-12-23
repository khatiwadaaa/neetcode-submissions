class Solution:
    def validPalindrome(self, s: str) -> bool:
        def ispalindrome(l,r):
            
            while l<r:
                if s[l]==s[r]:
                    l+=1
                    r-=1
                else:
                    return False
            return True
        l=0
        r=len(s)-1
        skipped=0
        
        while l<r:
            if s[l]==s[r]:
                l+=1
                r-=1
            elif s[l]!=s[r]:
                return ispalindrome(l+1,r) or ispalindrome(l,r-1)
        return True
                    