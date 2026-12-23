# Pascal's Triangle II

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `rowIndex`, return the `rowIndexth` (**0-indexed**) row of the **Pascal's triangle**.

In **Pascal's triangle**, each number is the sum of the two numbers directly above it as shown:

 

Original
Python3
 **Example 1:** 

```
Input: rowIndex = 3
Output: [1,3,3,1]

```

 **Example 2:** 

```
Input: rowIndex = 0
Output: [1]

```

 **Example 3:** 

```
Input: rowIndex = 1
Output: [1,1]

```

 

 **Constraints:** 

- `0 <= rowIndex <= 33`

 

 **Follow up:** Could you optimize your algorithm to use only `O(rowIndex)` extra space?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.1 MB (beats 57.26%)  
**Submitted:** 2026-12-23T06:38:22.565Z  

```py
class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        r = rowIndex
        ans = []
        for i in range(r+1):
            row = [1]*(i+1)
            for j in range(1,i):
                row[j] = ans[i-1][j-1] + ans[i-1][j]
            ans.append(row)
        return ans[r]
            
```

---

[View on LeetCode](https://leetcode.com/problems/pascals-triangle-ii/)