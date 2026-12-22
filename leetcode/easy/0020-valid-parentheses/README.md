# Valid Parentheses

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

- Open brackets must be closed by the same type of brackets.
- Open brackets must be closed in the correct order.
- Every close bracket has a corresponding open bracket of the same type.

 

Original
Python3
 **Example 1:** 

 **Input:** s = "()"

 **Output:** true

 **Example 2:** 

 **Input:** s = "()[]{}"

 **Output:** true

 **Example 3:** 

 **Input:** s = "(]"

 **Output:** false

 **Example 4:** 

 **Input:** s = "([])"

 **Output:** true

 **Example 5:** 

 **Input:** s = "([)]"

 **Output:** false

 

 **Constraints:** 

- `1 <= s.length <= 104`
- `s` consists of parentheses only `'()[]{}'`.

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 52.47%)  
**Memory:** 19 MB (beats 95.68%)  
**Submitted:** 2026-12-22T04:48:34.444Z  

```py
class Solution:
    def isValid(self, s: str) -> bool:
        l = []
        for ele in s:
            if(ele in "({["):
                l.append(ele)
            elif len(l)>0 and (
                (l[-1]=='(' and ele==')') or
                (l[-1]=='[' and ele==']') or
                (l[-1]=='{' and ele=='}')
            ):
                l.pop()
            else:
                return False
        return len(l)==0

```

---

[View on LeetCode](https://leetcode.com/problems/valid-parentheses/)