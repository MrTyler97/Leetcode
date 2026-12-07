'''
DESCRIPTION (inspired by Leetcode.com)
Write a function to check if a person can attend all 
the meetings scheduled without any time conflicts. Given an array intervals,
where each element [s1, e1] represents a meeting starting at time s1 and ending at time e1, 
determine if there are any overlapping meetings. If there is no overlap between any meetings, return true; otherwise, return false.

Note that meetings ending and starting at the same time, such as (0,5) and (5,10), do not conflict.

Input:

intervals = [(1,5),(3,9),(6,8)]
Output:

false
Explanation: The meetings (1,5) and (3,9) overlap.

Input:

intervals = [(10,12),(6,9),(13,15)]
Output:

true
Explanation: There are no overlapping meetings, so the person can attend all.
'''
intervals = [(1,5),(3,9),(6,8)]
intervals2 = [(10,12),(6,9),(13,15)]

def canAttendMeetings(intervals: list[list[int]]) -> bool:
    intervals.sort()
    
    for i in range(len(intervals)):
        for j in range(i + 1, len(intervals[i])):
            if intervals[i][j] > intervals[j][i]:
                return False
    return True
                
def canAttendMeetingsImproved(intervals: list[list[int]]) -> bool: 
    if not intervals:
        return True
    # Sort all arr
    intervals.sort(key=lambda x: x[0])
    
    for i in range(1, len(intervals)):
        # first index of next arr < last index of prev arr
        if intervals[i][0] < intervals[i-1][1]:
            return False
    
    return True
ans = canAttendMeetingsImproved(intervals2)

print(ans)