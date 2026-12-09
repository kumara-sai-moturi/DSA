class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n = len(nums)
        j = 0
        for i in range(n):
            if(nums[i]!=0):
                if(i!=j):
                    nums[i],nums[j] = nums[j],nums[i]
                j+=1
            


        