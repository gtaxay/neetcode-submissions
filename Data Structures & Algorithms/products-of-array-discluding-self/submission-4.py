class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # need presum and postsum

        pre = 1
        sol = [1 for _ in range(len(nums))]

        # set plist as current pre
        for i in range(len(nums)):
            sol[i] = pre
            pre = pre * nums[i]
        
        post = 1
        for i in range(len(nums) - 1, -1, -1):
            sol[i] = sol[i] * post
            post = post * nums[i]
        
        return sol


        








        