class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        lst = list(num)
        stack = []

        for num in lst:
            while stack and k>0 and num < stack[-1]:
                stack.pop()
                k-=1
            stack.append(num)
        if k > 0:
            stack = stack[:-k]
        result = "".join(stack).lstrip('0') or '0'
        return result