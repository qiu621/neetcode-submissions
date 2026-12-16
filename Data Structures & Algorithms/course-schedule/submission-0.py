class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        edges = defaultdict(list)
        indegrees = defaultdict(int)
        for u, v in prerequisites:
            edges[v].append(u)
            indegrees[u] += 1
        
        queue = deque([u for u in range(numCourses) if indegrees[u] == 0])
        courses_taken = 0
        while queue:
            u = queue.pop()
            courses_taken += 1
            
            for v in edges[u]:
                indegrees[v] -= 1
                if indegrees[v] == 0:
                    queue.append(v)
            

        return courses_taken >= numCourses
