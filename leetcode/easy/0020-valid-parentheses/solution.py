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
