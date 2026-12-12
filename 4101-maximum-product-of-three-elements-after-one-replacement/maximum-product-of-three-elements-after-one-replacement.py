class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first,second=0,0
        for x in nums:
            val=abs(x)
            if second<val:
                if first<val:
                    second=first
                    first=val
                else:
                    second=val
        return first*second*100000