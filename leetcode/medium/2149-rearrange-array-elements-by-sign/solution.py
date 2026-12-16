class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        k = [0]*len(nums)
        i = 0
        j = 1
        for ele in nums:
            if(ele>0):
                k[i] = ele
                i+=2
            else:
                k[j] = ele
                j+=2
        return k