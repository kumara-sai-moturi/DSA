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
            
