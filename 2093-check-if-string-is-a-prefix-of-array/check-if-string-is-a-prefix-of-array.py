class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=""
        i=0
        while(i<len(words) and len(res)<len(s)):
            res+=words[i]
            if res==s:
                return True
            # print(res)
            i+=1
        return False