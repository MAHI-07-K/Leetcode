class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]
        for x in s: 
            if stack and abs(ord(x)-ord(stack[-1]))%24==1:
                # print(abs(ord(x)-ord(res[-1])))
                stack.pop()
            else:
                stack.append(x)
        return "".join(stack)