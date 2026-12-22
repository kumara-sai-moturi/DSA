# Pascal's Triangle

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer `numRows`.

Return the first `numRows` of **Pascal's triangle**.

In **Pascal's triangle**, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1, as shown below:

 

Original
Python3
 **Example 1:** 

```
Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

```

 **Example 2:** 

```
Input: numRows = 1
Output: [[1]]

```

 

 **Constraints:** 

- `1 <= numRows <= 30`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.2 MB (beats 61.58%)  
**Submitted:** 2026-12-22T05:20:28.035Z  

```py
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans = []
        n = numRows
        for i in range(n):
            row = [1]*(i+1)
            for j in range(1,i):
                row[j] = ans[i-1][j-1] + ans[i-1][j]
            ans.append(row)
        return ans
            

```

---

[View on LeetCode](https://leetcode.com/problems/pascals-triangle/)