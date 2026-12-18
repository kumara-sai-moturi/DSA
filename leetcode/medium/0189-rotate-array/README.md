# Rotate Array

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, rotate the array to the right by `k` steps, where `k` is non-negative.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]

```

 **Example 2:** 

```
Input: nums = [-1,-100,3,99], k = 2
Output: [3,99,-1,-100]
Explanation: 
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-231 <= nums[i] <= 231 - 1`
- `0 <= k <= 105`

 

 **Follow up:** 

- Try to come up with as many solutions as you can. There are at least **three** different ways to solve this problem.
- Could you do it in-place with `O(1)` extra space?

## Solution

**Language:** Python  
**Runtime:** 131 ms (beats 41.59%)  
**Memory:** 35 MB (beats 77.26%)  
**Submitted:** 2026-12-18T06:21:00.121Z  

```py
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

        

```

---

[View on LeetCode](https://leetcode.com/problems/rotate-array/)