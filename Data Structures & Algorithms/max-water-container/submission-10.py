class Solution:
    def maxArea(self, heights: List[int]) -> int:

        area = 0

        # move higher left or higher right
        # move front
        # two pointer

        front, back = 0, len(heights) - 1

        while front < back:

            area = max(area, min(heights[front], heights[back]) * (back - front))
            
            if heights[front] > heights[back]:
                back -= 1
            else:
                front += 1
        
        return area

        