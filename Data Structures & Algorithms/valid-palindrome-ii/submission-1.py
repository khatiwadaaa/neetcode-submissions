class Solution:
    def validPalindrome(self, s: str) -> bool:
        def ispalindrome(word):
            left=0
            right=len(word)-1
            while left<right:
                if word[left]==word[right]:
                    left+=1
                    right-=1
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
                return ispalindrome(s[l:r]) or ispalindrome(s[l+1:r+1])
        return True
                    