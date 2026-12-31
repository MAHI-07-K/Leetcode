class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        for x in edges[0]:
            if x in edges[1]:
                return x
        return 0
        