class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        # kth largetst element
        # max heap (- min heap)

        minHeap = [-n for n in nums]

        heapq.heapify(minHeap)

        # now min heap
        for i in range(k):
            num = heapq.heappop(minHeap)
            if i == k - 1:
                return -(num)

        
            
        