class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ordering = []
        indegrees = defaultdict(int)
        edges = defaultdict(list)

        for u, v in prerequisites:
            indegrees[u] += 1
            edges[v].append(u)
        
        queue = deque([course for course in range(numCourses) if indegrees[course] == 0])

        while queue:
            u = queue.popleft()
            ordering.append(u)
            for v in edges[u]:
                indegrees[v] -= 1
            
                if indegrees[v] == 0:
                    queue.append(v)

        return [] if len(ordering) != numCourses else ordering