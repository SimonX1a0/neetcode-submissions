class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ''
        for s in strs:
            output += str(len(s))
            output += '#'
            output += s
        return output

    def decode(self, s: str) -> List[str]:
        res = []
        p = 0
        while p < len(s):
            n = ''
            while s[p] != '#':
                n += s[p]
                p+=1
            n = int(n)
            p += 1
            temp = ''
            for _ in range(n):
                temp += s[p]
                p+=1
            res.append(temp)
        return res
            

