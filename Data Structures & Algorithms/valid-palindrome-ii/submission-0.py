class Solution:
    def validPalindrome(self, s: str) -> bool:
        if s==s[::-1]:
            return True
        i=0
        while i<len(s):
            temp=s[:i]+s[i+1:]
            if temp==temp[::-1]:
                return True
            i+=1
        return False