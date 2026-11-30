class Solution:
    def maxDepth(self, s: str) -> int:
        paran=['(',')','{','}','[',']']
        i=0
        length=len(s)
        open_paran=[]
        hash_map={'}':'{',']':'[',')':'('}
        max_len=0
        while i<length:
            if s[i] in paran:
                if s[i] in hash_map:
                    max_len=max(max_len,len(open_paran))
                    open_paran.pop(-1)
                else:
                    open_paran.append(s[i])
            i+=1
        return max_len


        