class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        # bruthe force is sort then check
        # need O(n)

        # find start

        total = 0
        numSet = set(nums)

        for n in numSet:
            if n - 1 not in numSet:
                length = 1
                while n + length in numSet:
                    length += 1

                total = max(total, length)

        return total
                
        