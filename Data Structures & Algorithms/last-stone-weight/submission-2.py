class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        # want the two heaviest stones
        # need max heap
        # python has - min heap

        heap = [-n for n in stones]

        heapq.heapify(heap)

        while len(heap) > 1:
            first = heapq.heappop(heap)
            second = heapq.heappop(heap)

            # first = -8
            # second = -7

            # do first - second
            if second > first:
                heapq.heappush(heap, first - second)
        
        # still negative
        heap.append(0)
        return abs(heap[0])


        