class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        arr = {}
        for i in range(0,n):
            ele = target - nums[i]
            if(ele in arr):
                return [arr[ele],i]
            arr[nums[i]] = i
        return []
