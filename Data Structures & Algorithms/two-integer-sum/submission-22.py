class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        found = {}

        for i,n in enumerate(nums):
            if target - n in found:
                return [found.get(target - n), i]
            else:
                found[n] = i
            

        