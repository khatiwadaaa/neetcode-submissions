class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        common=strs[0]
        for i in range(1, len(strs)):
            for j in range(len(common)):
                if len(strs[i])>j:
                    if strs[i][j]!=common[j]:
                        common=common[:j]
                        break
                else:
                    common=strs[i]
        return common
