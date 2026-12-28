# 4Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array `nums` of `n` integers, return *an array of all the **unique** quadruplets* `[nums[a], nums[b], nums[c], nums[d]]` such that:

- `0 <= a, b, c, d < n`
- `a`, `b`, `c`, and `d` are **distinct**.
- `nums[a] + nums[b] + nums[c] + nums[d] == target`

You may return the answer in **any order**.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [1,0,-1,0,-2,2], target = 0
Output: [[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]

```

 **Example 2:** 

```
Input: nums = [2,2,2,2,2], target = 8
Output: [[2,2,2,2]]

```

 

 **Constraints:** 

- `1 <= nums.length <= 200`
- `-109 <= nums[i] <= 109`
- `-109 <= target <= 109`

## Solution

**Language:** Python  
**Runtime:** 401 ms (beats 50.33%)  
**Memory:** 19.2 MB (beats 76.59%)  
**Submitted:** 2026-12-28T16:35:14.025Z  

```py
class Solution:
    def fourSum(self, nums, target):
        n = len(nums)
        outer = []
        nums.sort()

        for i in range(n-3):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            for j in range(i+1, n-2):
                if j > i+1 and nums[j] == nums[j-1]:
                    continue

                l = j+1
                r = n-1

                while l < r:
                    total = nums[i] + nums[j] + nums[l] + nums[r]

                    if total == target:
                        inner = [nums[i], nums[j], nums[l], nums[r]]
                        outer.append(inner)

                        l += 1
                        r -= 1

                        while l < r and nums[l] == nums[l-1]:
                            l += 1

                        while l < r and nums[r] == nums[r+1]:
                            r -= 1

                    elif total < target:
                        l += 1

                    else:
                        r -= 1

        return outer
```

---

[View on LeetCode](https://leetcode.com/problems/4sum/)