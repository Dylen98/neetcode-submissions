class Solution:
    def isValid(self, s: str) -> bool:
       
        stack: list[str] = []
        bracekts: dict[str:str] = {
            ')': '(',
            ']': '[',
            '}': '{'
        }
        
        for bracket in s:
            if bracket in bracekts:
                if stack and stack[-1] == bracekts[bracket]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(bracket)
        return True if not stack else False                