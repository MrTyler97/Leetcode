'''
Given an integer array nums and an integer k, write a function to identify the highest possible sum of a subarray within nums, where the subarray meets the following criteria: its length is k, and all of its elements are unique. If no such subarray exists, return 0.

Example 1: Input:

nums = [3, 2, 2, 3, 4, 6, 7, 7, -1]
k = 4
Output:

20
Explanation: The subarrays of nums with length 4 are:

[3, 2, 2, 3] # elements 3 and 2 are repeated.
[2, 2, 3, 4] # element 2 is repeated.
[2, 3, 4, 6] # meets the requirements and has a sum of 15.
[3, 4, 6, 7] # meets the requirements and has a sum of 20.
[4, 6, 7, 7] # element 7 is repeated.
[6, 7, 7, -1] # element 7 is repeated.
We return 20 because it is the maximum subarray sum of all the subarrays that meet the conditions.

Example 2: Input:

nums = [5, 5, 5, 5, 5]
k = 3
Output:

0
Explanation: Every subarray of length 3 contains duplicate elements, so no valid subarray exists. Return 0.
'''

nums = [3, 2, 2, 3, 4, 6, 7, 7, -1]
k = 4

def maxSum(nums: list[int], k: int) -> int:
    ans = float('-inf')
    dic = {}
    running_sum = 0
    start = 0
    
    for end in range(len(nums)):
        running_sum += nums[end]
        # Add num to dictionary with its count (+1) or 0 if first 
        dic[nums[end]] = dic.get(nums[end], 0) + 1 
        if end - start + 1 == k:
            # Ensure dic length is size k
            if len(dic) == k:
                ans = max(ans, running_sum)
            running_sum -= nums[start]
            dic[nums[start]] -= 1
            if dic[nums[start]] == 0:
                del dic[nums[start]]
            start += 1
            
    return 0 if ans == float('-inf') else ans

ans = maxSum(nums, k)
print(ans)