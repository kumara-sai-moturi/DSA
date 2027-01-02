# Count of Smaller Numbers After Self

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

Given an integer array `nums`, return *an integer array* `counts` *where* `counts[i]` *is the number of smaller elements to the right of* `nums[i]`.

 

Original
Python3
 **Example 1:** 

```
Input:
nums = [5, 2, 6, 1]
Output: [2,1,1,0]
Explanation:
To the right of 5 there are 2 smaller elements (2 and 1).
To the right of 2 there is only 1 smaller element (1).
To the right of 6 there is 1 smaller element (1).
To the right of 1 there is 0 smaller element.

```

 **Example 2:** 

```
Input:
nums = [-1]
Output: [0]

```

 **Example 3:** 

```
Input:
nums = [-1, -1]
Output: [0,0]

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

## Solution

**Language:** Python  
**Runtime:** 1288 ms (beats 32.49%)  
**Memory:** 49.4 MB (beats 35.83%)  
**Submitted:** 2027-01-02T16:04:26.537Z  

```py

class Solution:
    def countSmaller(self, nums):
        n = len(nums)
        counts = [0] * n

        arr = [(nums[i], i) for i in range(n)]

        self.mergesort(arr, counts)

        return counts

    def mergesort(self, arr, counts):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2

        left = self.mergesort(arr[:mid], counts)
        right = self.mergesort(arr[mid:], counts)

        return self.merge(left, right, counts)

    def merge(self, left, right, counts):
        res = []
        i = 0
        j = 0
        smaller = 0

        while i < len(left) and j < len(right):

            if left[i][0] <=  right[j][0]:
                counts[left[i][1]] += smaller

                res.append(left[i])
                i += 1

            else:
                smaller += 1
                res.append(right[j])
                j += 1

        while i < len(left):
            counts[left[i][1]] += smaller
            res.append(left[i])
            i += 1

        while j < len(right):
            res.append(right[j])
            j += 1

        return res

```

---

[View on LeetCode](https://leetcode.com/problems/count-of-smaller-numbers-after-self/)