class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = []
        for i in range(n):
            if i % 2 == 0:
                ans.append(s[i])
            else:
                char = chr(ord(s[i - 1]) + int(s[i]))
                ans.append(char)

        return ''.join(ans)
