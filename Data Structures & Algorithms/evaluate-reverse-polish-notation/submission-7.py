class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for element in tokens:
            if element in ["+", "-", "*", "/"]:
                r = stack.pop()
                l = stack.pop()
                if element == "+":
                    res = l + r
                elif element == "-":
                    res = l - r
                elif element == "*":
                    res = l * r
                else:
                    res = int(l / r)
                stack.append(res)
            else:
                stack.append(int(element))
        return stack[0]