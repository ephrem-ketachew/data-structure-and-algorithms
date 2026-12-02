class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        def dfs(x: int, cycle: list) -> None:
            cycle.append(x)
            seen.add(x)
            for y in network[x]:
                if not y in seen:
                    dfs(y, cycle)
                
        network = defaultdict(list)
        for x, y in pairs:
            network[x].append(y)
            network[y].append(x)
           
        connected_components = []
        seen = set()
        for x in network:
            if x not in seen:
                cycle = []
                dfs(x, cycle)
                connected_components.append(cycle)
                
        arr = list(s)
        for cycle in connected_components:
            indices = sorted(cycle)
            chars = sorted(s[i] for i in indices)
            for i in range(len(indices)):
                idx = indices[i]
                arr[idx] = chars[i]
                
        return ''.join(arr)