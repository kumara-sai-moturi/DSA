class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ans = {}
        for ele in strs:
            key = ''.join(sorted(ele))
            if(key in ans):
                ans[key].append(ele)
            else:
                ans[key] = [ele]
        return list(ans.values())