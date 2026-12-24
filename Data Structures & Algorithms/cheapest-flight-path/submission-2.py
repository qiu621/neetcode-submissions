class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # adj = defaultdict(list)

        # for u, v, cost in flights:
        #     adj[u].append((v, cost))

        # heap = [(0, src, 0)]
        # visited = set()

        # while heap:
        #     cost, u, stops = heapq.heappop(heap)
        #     if (u, stops) in visited:
        #         continue

        #     visited.add((u, stops))

        #     if u == dst:
        #         return cost

        #     for v, nxt_cost in adj[u]:
        #         if v == dst and (v, stops) not in visited:
        #             heapq.heappush(heap, (cost + nxt_cost, v, stops))
        #         elif k > stops and (v, stops+1) not in visited:
        #             heapq.heappush(heap, (cost + nxt_cost, v, stops+1))
        # return -1
                

        cost = [float('inf')] * n
        cost[src] = 0
        for _ in range(k+1):
            nxt_cost = cost.copy()
            for u, v, price in flights:
                nxt_cost[v] = min(cost[u] + price, nxt_cost[v])
            cost = nxt_cost
        return cost[dst] if cost[dst] != float('inf') else -1