class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        w=len(word)
        a=len(abbr)
        i,j=0,0
        num=''
        len_a=0
        while i<w and j<a:
            if abbr[j].isdigit():
                if abbr[j]=='0':
                    return False
                num+=abbr[j]
                j+=1
                while j<a and abbr[j].isdigit():
                    num+=abbr[j]
                    j+=1
                len_a+=int(num)
                i+=int(num)
                num=''
            else:
                if word[i]==abbr[j]:
                    i+=1
                    j+=1
                else:
                    return False
        print(i,len_a,w,a)
        return i==w and j==a
            

                


        


