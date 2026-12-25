# Group Anagrams

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array of strings `strs`, group the anagrams together. You can return the answer in **any order**.

 

Original
Java
 **Example 1:** 

 **Input:** strs = ["eat","tea","tan","ate","nat","bat"]

 **Output:** [["bat"],["nat","tan"],["ate","eat","tea"]]

 **Explanation:** 

- There is no string in strs that can be rearranged to form `"bat"`.
- The strings `"nat"` and `"tan"` are anagrams as they can be rearranged to form each other.
- The strings `"ate"`, `"eat"`, and `"tea"` are anagrams as they can be rearranged to form each other.

 **Example 2:** 

 **Input:** strs = [""]

 **Output:** [[""]]

 **Example 3:** 

 **Input:** strs = ["a"]

 **Output:** [["a"]]

 

 **Constraints:** 

- `1 <= strs.length <= 104`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Solution

**Language:** Java  
**Runtime:** 8 ms (beats 44.48%)  
**Memory:** 48.9 MB (beats 90.11%)  
**Submitted:** 2026-12-25T04:37:09.485Z  

```java
class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, List<String>> map = new HashMap<>();
        for(String s:strs){
            char ch[] = s.toCharArray();
            Arrays.sort(ch);
            String key = new String(ch);
            if(!map.containsKey(key)){
                map.put(key,new ArrayList<>());
            }
            map.get(key).add(s);
        }
        return new ArrayList<>(map.values());

    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/group-anagrams/)