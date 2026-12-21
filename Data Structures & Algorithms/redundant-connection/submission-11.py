class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # queue = deque([(edges[0][0], None)])

        adj = defaultdict(list)
        invertices = defaultdict(int)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            invertices[u] += 1
            invertices[v] += 1
        
        queue = deque([u for u in invertices if invertices[u] == 1])

        while queue:
            u = queue.popleft()
            invertices[u] -= 1
            for v in adj[u]:
                invertices[v] -= 1
                if invertices[v] == 1:
                    queue.append(v)

                    
        cycle_nodes = set([u for u in invertices if invertices[u] == 2])
        for u, v in edges[::-1]:
            if u in cycle_nodes and v in cycle_nodes:
                return [u, v]

        