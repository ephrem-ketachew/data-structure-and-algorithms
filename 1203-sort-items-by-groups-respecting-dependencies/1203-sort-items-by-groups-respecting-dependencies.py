class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
                
        groups_adj = defaultdict(list)
        items_adj = defaultdict(list)
        groups_in_degree = [0] * m
        items_in_degree = [0] * n
        for i, items in enumerate(beforeItems):
            curr_group = group[i]
            for prev_item in items:
                prev_group = group[prev_item]
                
                items_in_degree[i] += 1
                items_adj[prev_item].append(i)
                
                if prev_group != curr_group:
                    groups_in_degree[curr_group] += 1
                    groups_adj[prev_group].append(curr_group)
                    
        def topo_sort(adj: defaultdict[list], in_degree: List[int], length: int) -> List[int]:
            queue = deque([i for i in range(length) if in_degree[i] == 0])
            result = []
            while queue:
                node = queue.popleft()
                result.append(node)
                for neighbor in adj[node]:
                    in_degree[neighbor] -= 1
                    if in_degree[neighbor] == 0:
                        queue.append(neighbor)
                        
            return result if len(result) == length else []
        
        groups_order = topo_sort(groups_adj, groups_in_degree, m)
        items_order = topo_sort(items_adj, items_in_degree, n)
        
        if not groups_order or not items_order:
            return []
        
        items_bucket = defaultdict(list)
        for item in items_order:
            group_id = group[item]
            items_bucket[group_id].append(item)
            
        ans = []
        for group_id in groups_order:
            ans.extend(items_bucket[group_id])
            
        return ans