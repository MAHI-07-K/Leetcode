class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        maper=defaultdict(int)
        for x in s:
            maper[x]+=1
        
        return sum(sorted(maper.values(), reverse=True)[k:])