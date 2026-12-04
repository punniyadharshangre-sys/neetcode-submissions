class Solution:
    def helper(self,s):
        new_s=''
        i=0
        while i<len(s):
            if s[i]=='#':
                if new_s:
                    new_s=new_s[:-1]
            else:
                new_s+=s[i]
            i+=1
        return new_s
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        new_s=self.helper(s)
        new_t=self.helper(t)
        return new_s==new_t

        
