# Longest Substring Without Repeating Characters

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string `s`, find the length of the **longest** **substring** without duplicate characters.

 

Original
Python3
 **Example 1:** 

```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.

```

 **Example 2:** 

```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.

```

 **Example 3:** 

```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

```

 

 **Constraints:** 

- `0 <= s.length <= 105`
- `s` consists of English letters, digits, symbols and spaces.

## Solution

**Language:** Python  
**Runtime:** 211 ms (beats 57.03%)  
**Memory:** 20 MB (beats 30.24%)  
**Submitted:** 2026-12-18T04:01:27.680Z  

```py
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = set()
        l = 0
        maxi = 0
        for r in range(len(s)):
            while(s[r] in ans):
                ans.remove(s[l])
                l +=1
            ans.add(s[r])
            maxi = max(maxi,r-l+1)
        return maxi


```

---

[View on LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/)