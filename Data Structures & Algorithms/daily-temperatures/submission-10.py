class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:


        output = [0 for i in range(len(temperatures))]
        stack = []

        # stack bc until
        # stack has both pos and val

        # if value is lower then pop

        for i,t in enumerate(temperatures):
            
            while stack and t > stack[-1][1]:
                index, temp = stack.pop()
                output[index] = i - index
            
            stack.append((i,t))
        
        return output





        