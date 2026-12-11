class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        if s == t:
            return True

        i = j = 0
        while i < m and j < n:
            if s[i] == t[j]:
                i += 1
                j += 1
            else:
                j += 1

        if i == m:
            return True

        a = b = -1
        for ch in s:
            nb = t.find(ch, b + 1)
            b = min(a + 1, n if nb == -1 else nb)

            na = t.find(ch, a + 1)
            a = n if na == -1 else na
            if b == n:
                return False

        return True

        