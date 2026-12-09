class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        arr = set()
        for i in range(len(nums)):
            if(nums[i] in arr):
                return True
            arr.add(nums[i])
        return False
        