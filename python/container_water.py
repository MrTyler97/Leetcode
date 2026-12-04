"""
Given an array heights where each element represents the height of a vertical line, pick two lines to act as the walls of a container. 
Return the maximum area (amount of water) the container can hold.

What is area? Width × height, where width is the distance between walls,
and height is the shorter wall (water overflows at the shorter wall).

Example 1:

heights = [3, 4, 1, 2, 2, 4, 1, 3, 2]

Output: 21  # walls at indices 0 and 7 (both height 3): width=7, height=3, area=21
Example 2:

heights = [1, 2, 1]
Output: 2  # walls at indices 0 and 2: width=2, height=min(1,1)=1, area=2
"""

heights = [3, 4, 1, 2, 2, 4, 1, 3, 2]
heights2 = [1, 2, 1]
# Brute Force
def max_area(heights: list[int]) -> int:
    area = 0
    i = 0
    j = len(heights) - 1
    # width = right - left 
    # for left, right in enumerate(heights):
    for i in range(len(heights)):
            for j in range(len(heights)):
                temp = (j - i) * (heights[j])
                if temp > area:
                    area = temp
    return area    

def max_area_Improved(heights: list[int]) -> int:
    left, right = 0, len(heights) -1
    current_max = 0
    
    while left < right:
        width = right - left
        # Get minimum height
        height = min(heights[left], heights[right])
        current_area = width * height
        # Get highest area 
        current_max = max(current_max, current_area)
        
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return current_max


ans = max_area(heights2)
print(ans)