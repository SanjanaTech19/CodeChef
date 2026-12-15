class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) % 2 != 0:
            return False

        mapping = {")": "(", "}": "{", "]": "["}
        stack = []

        for i in s:
            if i in mapping:
                if not stack or mapping[i] != stack.pop():
                    return False
            else:
                stack.append(i)

        return len(stack) == 0


