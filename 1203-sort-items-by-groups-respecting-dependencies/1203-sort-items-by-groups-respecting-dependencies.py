class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        itemGraph = [[] for _ in range(n)]
        item_indeg = [0]*n
        for i in range(n):
            for beforeItem in beforeItems[i]:
                itemGraph[beforeItem].append(i)
                item_indeg[i] += 1       
        groupGraph = [[] for _ in range(m)]
        grp_indeg = [0]*m
        for i in range(n):
            cur_group = group[i]
            for beforeItem in beforeItems[i]:
                if cur_group == group[beforeItem] or cur_group in groupGraph[group[beforeItem]]:continue
                if group[beforeItem] in groupGraph[cur_group]:return []
                groupGraph[group[beforeItem]].append(cur_group)
                grp_indeg[cur_group] += 1
        def topoSort(adj,indeg):
            n = len(indeg)
            queue = deque() 
            res = []
            for i in range(n):
                if indeg[i] == 0:
                    queue.append(i)
            while queue:
                top = queue.popleft()
                res.append(top)
                for next_node in adj[top]:
                    indeg[next_node] -= 1
                    if indeg[next_node] == 0:
                        queue.append(next_node)
            return res 
        grp_order = topoSort(groupGraph,grp_indeg)
        item_order = topoSort(itemGraph,item_indeg)
        print(grp_order)
        print(item_order)
        if len(grp_order) != m or len(item_order) != n:return []
        grp_map = {i:[] for i in range(m)}
        ans = []
        for ele in item_order:
            grp_map[group[ele]].append(ele)
        for grp in grp_order:
            ans.extend(grp_map[grp])
        return ans        



        