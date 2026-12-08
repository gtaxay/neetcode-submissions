class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # sliding set window
        length = 0
        window = set()

        front, back = 0, 0

        while back < len(s):
            
            while s[back] in window:
                window.remove(s[front])
                front += 1
            
            window.add(s[back])
            length = max(length, len(window))
            back += 1
        
        return length
        

        