class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k = k % n
        self.swap(0,n-1,nums)
        self.swap(0,k-1,nums)
        self.swap(k,n-1,nums)
    def swap(self,a,b,nums):
        while(a<=b):
            temp = nums[a]
            nums[a] = nums[b]
            nums[b] = temp
            a+=1
            b-=1

        
