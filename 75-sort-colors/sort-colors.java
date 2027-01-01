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