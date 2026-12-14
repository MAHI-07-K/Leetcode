class Solution:
    def replaceDigits(self, s: str) -> str:
        res=''
        for i in range(len(s)):
            if '0'<=s[i]<='9':
                
                res+=shift(s[i-1],s[i])
            else:
                res+=s[i]
        return res
def shift(c:str,x:str) ->chr:
    # 
    return chr(ord(c)+ord(x)-ord('0'))
