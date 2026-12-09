class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        hash_map = defaultdict(set)
        for old, new in mappings:
            hash_map[old].add(new)
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            possible = True
            for j in range(i, i + m):
                if s[j] != sub[j - i]:
                    if s[j] not in hash_map[sub[j - i]]:
                        possible = False
                        break
            if possible:
                return True

        return False

