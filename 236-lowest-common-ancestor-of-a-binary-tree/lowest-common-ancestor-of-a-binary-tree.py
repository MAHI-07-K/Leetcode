# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        first=[]
        second=[]
        def dfs(root,target,res)->bool:
            if root.val==target.val:
                res.append(root)
                return True
            
            if root.left is not None:
                if dfs(root.left,target,res):
                    res.append(root)
                    return True
            
            if root.right is not None:
                if dfs(root.right,target,res):
                    res.append(root)
                    return True

            return False
        dfs(root,p,first)
        dfs(root,q,second)
        first.reverse()
        second.reverse()
        # print(first,second)
        i=0
        res=None
        while i<len(first) and i<len(second):
            if first[i]==second[i]:
                res=first[i]
            i+=1
        return res