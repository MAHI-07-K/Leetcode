class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapper={}
        for i in range(len(nums)):
            mapper[nums[i]]=i
        
        for x in operations:
            key,value=x
            nums[mapper[key]]=value
            mapper[value]=mapper[key]

        return nums
        