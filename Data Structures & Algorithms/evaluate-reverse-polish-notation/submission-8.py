class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token in "+-*/":
                r = stack.pop()
                l = stack.pop()
                res = 0
                if token == "+":
                    res = l + r
                elif token == "-":
                    res = l - r
                elif token == "*":
                    res = l * r
                else:
                    res = int(l / r)
                stack.append(res)
            else:
                stack.append(int(token))
        return stack[0]