class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # frequency list
        # use map

        count = {}


        for n in nums:
            count[n] = count.get(n, 0) + 1

        # at this point each number is counted
        # now need to put them in an array of counts
        # how many things are seen i times
        # length of array is len(nums) + 1

        sol = [[] for i in range(len(nums) + 1)]

        # add to buckets
        for key, value in count.items():
            sol[value].append(key)
        
        output = []

        # check each list in reversed order
        # append then check length to include even last character
        for out in reversed(sol):
            for c in out:
                output.append(c)
                if k == len(output):
                    return output
                
        



        
        