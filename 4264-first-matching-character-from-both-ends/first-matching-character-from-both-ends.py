class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        size=len(s)
        for i in range((size//2)+1):
            if s[i]==s[size-i-1]:
                return i
        return -1