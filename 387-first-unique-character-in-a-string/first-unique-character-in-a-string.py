class Solution:
    def firstUniqChar(self, s: str) -> int:
        k = {}
        for i in s:
            if i in k:
                k[i]+=1
            else:
                k[i] = 1
        for i in range(len(s)):
            if(k[s[i]]==1):
                return i
        return -1
