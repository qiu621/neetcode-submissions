class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # costs = [[0] * len(points) for _ in range(len(points))]
        # for i in range(len(points)):
        #     for j in range(len(points)):
        #         x1, y1 = points[i]
        #         x2, y2 = points[j]
        #         costs[i][j] = abs((x1-x2)) + abs(y1-y2)

        # visited = set([0])
        # min_costs = [costs[0][j] for j in range(len(points))]
        # cost = 0
        # while len(visited) != len(points):
        #     best, best_index = float('inf'), -1
        #     for i, min_cost in enumerate(min_costs):
        #          if i not in visited and min_cost < best:
        #             best_index, best = i, min_cost

        #     visited.add(best_index)
        #     cost += best
        #     for j in range(len(points)):
        #         min_costs[j] = min(min_costs[j], costs[best_index][j])
        # return cost
        n = len(points)
        connected = [False] * n
        min_costs = [float('inf')] * n
        cost = 0
        min_costs[0] = 0

        for _ in range(n):
            to_add = min((u for u in range(n) if not connected[u]), key=lambda i : min_costs[i])   
            connected[to_add] = True
            cost += min_costs[to_add]

            x1, y1 = points[to_add]
            for j in range(n):
                if not connected[j]:
                    x2, y2 = points[j]
                    min_costs[j] = min(min_costs[j], abs(y2-y1) + abs(x2-x1))      
        return cost   



        