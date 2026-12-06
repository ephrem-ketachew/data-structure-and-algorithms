class Solution:
    def thousandSeparator(self, n: int) -> str:
        s = str(n)
        if len(s) <= 3:
            return s

        ans = []
        i = len(s) - 1
        while i >= 0:
            end = max(-1, i - 3)
            for j in range(i, end, -1):
                ans.append(s[j])
            i -= 3
            if i >= 0:
                ans.append('.')

        ans.reverse()
        return ''.join(ans)