class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = [1]*len(nums)
        p = 1
        for i in range(len(nums)):
            prefix[i] = p
            p *= nums[i]
        sufix = [1]*len(nums)
        s = 1
        for i in range(len(nums)-1,-1,-1):
            sufix[i] = s
            s *= nums[i]
        ans = [1]*len(nums)
        for i in range(len(nums)):
            ans[i] = prefix[i]*sufix[i]
        return ans