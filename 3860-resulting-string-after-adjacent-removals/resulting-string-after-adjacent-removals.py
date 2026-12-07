class Solution:
    def resultingString(self, s: str) -> str:
        res=""
        for x in s: 
            if res and abs(ord(x)-ord(res[-1]))%24==1:
                # print(abs(ord(x)-ord(res[-1])))
                res=res[:len(res)-1]
            else:
                res+=x
        return res