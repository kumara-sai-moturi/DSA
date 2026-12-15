class Solution:
    def reverseWords(self, s: str) -> str:
        k = s.split(" ")
        res = []
        for i in range(len(k)):
            res.append(k[i][::-1])
        return " ".join(res)