class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        minHeap = []
        for x,y in points:
            # heappush needs (name, val)
            # heappop needs (name)
            dist = (x ** 2 + y ** 2)
            heapq.heappush(minHeap, [dist, x, y])
        
        heapq.heapify(minHeap)

        sol = []
        for i in range(k):
            dist, x, y = heapq.heappop(minHeap)
            sol.append([x,y])
        
        return sol



        