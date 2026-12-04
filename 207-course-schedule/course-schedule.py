class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        frq=defaultdict(list)
        for i in prerequisites:
            frq[i[0]].append(i[1])
        # print(frq)
        visited=list()
        cur=list()
        for course in range(numCourses):
            if not dfs(course,frq,visited,cur):
                return False
        return True

def dfs(num:int,frq:defaultdict,visited:list,cur:list) -> bool:
    
    if num in cur:
        return False
    if num in visited:
        return True

    visited.append(num)
    cur.append(num)
    nex=frq[num]
    # print(nex)
    for i in nex:
        if not dfs(i,frq,visited,cur):
            return False
    cur.remove(num)
    return True