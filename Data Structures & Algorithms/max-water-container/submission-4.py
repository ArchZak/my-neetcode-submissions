class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        given an array of int where i is height of bar there
        return max amount of water container can hold

        max area being 2 bars, the width*the smaller bar height

        will have at least 2, so width of at least 1
        height wont be negative*
        height can be 0

        approaches:

        left and right pointers:
            going to move up pointer depending on which is bigger
            so smaller one moves up one
            do the math then repeat until we're done
        """

        left, right = 0, len(heights)-1
        answer = (right-left)*min(heights[left],heights[right])
        while left < right:
            if heights[left] <= heights[right]:
                left+=1
            else:
                right-=1
            
            answer = max(answer, (right-left)*min(heights[left],heights[right]))
    
        return answer
            