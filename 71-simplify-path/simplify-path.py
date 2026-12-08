class Solution:
    def simplifyPath(self, path: str) -> str:
        arr=path.split('/')
        stack=[]
        print(arr)
        for x in arr:
            if x!="":
                if stack and '..'==x :
                    stack.pop()
                elif '.'!=x and '..'!=x:
                    stack.append(x)
        if not stack:
            return "/"
        return "/"+"/".join(stack)