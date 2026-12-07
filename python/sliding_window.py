'''
Given an array of integers nums and an integer k, find the maximum sum of any contiguous subarray of size k.
Example:
Input: nums = [2, 1, 5, 1, 3, 2], k = 3
Output: 9
Explanation: The subarray with the maximum sum is [5, 1, 3] with a sum of 9.
'''
nums = [2, 1, 5, 1, 3, 2]
k = 3

def maxSum(nums: list[int], k: int) -> int:
    ans = float('-inf')
    state = 0 # Sum of numbers
    start = 0 # Left edge
    # End 
    for end in range(len(nums)):
        #Add right most value to sum
        state += nums[end]
        #Check size
        if end - start + 1 == k:
            ans = max(ans,state)
            # Remove left most value
            state -= nums[start]
            # Slide left. value
            start += 1
            
    return ans 

ans = maxSum(nums, k)

print(ans)