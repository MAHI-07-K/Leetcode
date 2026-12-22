class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        maper=dict()
        for x in s:
            if x in maper:
                maper[x]+=1
            else:
                maper[x]=1
        vals=sorted(maper.values())
        if len(vals)<=k:
            return 0
        return sum(vals[:len(vals)-k])