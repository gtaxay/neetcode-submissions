class Solution:

    def encode(self, strs: List[str]) -> str:

        string = ""

        for s in strs:
            string += str(len(s)) + "#" + s
        
        return string

        # format is length, #, string

    def decode(self, s: str) -> List[str]:

        sol = []

        front, back = 0, 0

        while back < len(s):
            
            while s[back] != "#":
                back += 1
            
            length = int(s[front:back])
            
            front = back + 1
            back = front

            sol.append(s[front: back + length])

            front, back = back + length, back + length

        return sol
            



