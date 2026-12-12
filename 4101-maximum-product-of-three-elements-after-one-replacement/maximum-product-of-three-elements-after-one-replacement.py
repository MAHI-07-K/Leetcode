class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        temp_nums=[]
        for x in nums:
            if x !=0:
                temp_nums.append(abs(x))
        temp_nums.sort()
        size=len(temp_nums)
        if size<=1:
            return 0
        else:
            x,y=temp_nums[size-2:]
            return int(x*y*100000)