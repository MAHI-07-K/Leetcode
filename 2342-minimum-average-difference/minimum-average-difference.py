class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        pre_sum=list()
        for x in nums:
            if not pre_sum:
                pre_sum=[x]
            else:
                pre_sum.append(pre_sum[-1]+x)

        avg_dif,res=10e9,0
        for i in range(len(nums)-1):
            left=(pre_sum[i])//(i+1)
            right=(pre_sum[-1]-pre_sum[i])//(len(nums)-i-1)
            dif=abs(left-right)
            print(i,left,right)
            if avg_dif>dif:
                if dif==0:
                    return i
                else:
                    avg_dif=dif
                    res=i
        if avg_dif>pre_sum[-1]//len(nums):
            return len(nums)-1
            
        return res
