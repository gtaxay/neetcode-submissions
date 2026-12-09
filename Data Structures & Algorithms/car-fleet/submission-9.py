class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:


        # arrival times stack
        
        stack = []
        time = []

        for i in range(len(position)):
            time.append([position[i], speed[i]])

        # reverse sorted by position
        for p, s in sorted(time)[::-1]:

            ttt = (target - p) / s

            if  len(stack) == 0:
                stack.append(ttt)
            # if your slower add
            # not equal bc that means they will meet up at the end
            if stack[-1] < ttt:
                stack.append(ttt)
        
        return len(stack)


            
        