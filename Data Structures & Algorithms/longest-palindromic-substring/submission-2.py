class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s)==2 and s!=s[::-1]:
            return s[0]
        if len(s)==1:
            return s[0]
        left=0
        right=1
        palindrome=""
        for i in range(len(s)):
            for j in range(i,len(s)):
                if s[left:right+1]==s[left:right+1][::-1]:
                    if len(palindrome)<len(s[left:right+1]):
                        palindrome=s[left:right+1]
                right+=1
            left=i
            right=left+1
        return palindrome