class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        t = (n*(n+1))//2
        sum = 0
        for ele in nums:
            sum +=ele
        return t-sum