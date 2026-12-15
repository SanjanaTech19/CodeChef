class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s)%2!=0:
            return False
        else:
            
            mapping = {")": "(", "}": "{", "]": "["}
            stack = []

            for i in s:
                if i in mapping:
                    top = stack.pop()
                    if mapping[i] != top:
                        return False
                        break
                else:
                    stack.append(i)
            return (len(stack)==0)


