# Sort Colors

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an array `nums` with `n` objects colored red, white, or blue, sort them **in-place** so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

 

Original
Java
 **Example 1:** 

 **Input:** nums = [2,0,2,1,1,0]

 **Output:** [0,0,1,1,2,2]

 **Explanation:** 

The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.

 **Example 2:** 

 **Input:** nums = [2,0,1]

 **Output:** [0,1,2]

 **Explanation:** 

The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.

 

 **Constraints:** 

- `n == nums.length`
- `1 <= n <= 300`
- `nums[i]` is either 0, 1, or 2.

 

 **Follow up:**  Could you come up with a one-pass algorithm using only constant extra space?

## Solution

**Language:** Java  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 43.7 MB (beats 8.00%)  
**Submitted:** 2027-01-01T15:25:39.019Z  

```java
class Solution {
    public void sortColors(int[] nums) {
        int n = nums.length;
        int left = 0;
        int mid = 0;
        int right = n-1;
        while(mid<=right){
            if(nums[mid] == 0){
                swap(left,mid,nums);
                left++;
                mid++;
            }else if(nums[mid]==1){
                mid++;
            }else{
                swap(right,mid,nums);
                right--;
            }
        }
    }
    public static void swap(int a,int b,int nums[]){
        int temp = nums[a];
        nums[a] = nums[b];
        nums[b] = temp;
    }
}
```

---

[View on LeetCode](https://leetcode.com/problems/sort-colors/)