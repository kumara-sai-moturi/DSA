# Valid Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A phrase is a  **palindrome**  if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` *if it is a  **palindrome**, or* `false` *otherwise*.

 

Original
Python3
 **Example 1:** 

```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

```

 **Example 2:** 

```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

```

 **Example 3:** 

```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

```

 

 **Constraints:** 

- 1 <= s.length <= 2 * 105
- s consists only of printable ASCII characters.

## Solution

**Language:** Python  
**Runtime:** 7 ms (beats 81.98%)  
**Memory:** 19.7 MB (beats 48.78%)  
**Submitted:** 2026-12-11T12:37:57.932Z  

```py
class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = ""
        s = s.lower()
        
        for ele in s:
            if(ele.isalnum()):
                a+=ele
        b = ""
        for i in range(len(a)-1,-1,-1):
            b+=a[i]
        if(a==b):
            return True
        return False
            

```

---

[View on LeetCode](https://leetcode.com/problems/valid-palindrome/)