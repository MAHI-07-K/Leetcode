class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        res,sum=-10e9,0
        for i in range(len(nums)):
            sum+=nums[i]
            res=max(sum,res)
            if sum<0:
                sum=0
                continue
        
        return res