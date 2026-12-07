'''
You're given a list of intervals intervals that is already sorted by start time and has no overlaps,
plus a single interval newInterval. Write a function that returns a new list containing all the intervals 
after newInterval has been inserted. The returned list must stay sorted by start time and have no overlaps, 
so any intervals that overlap once newInterval is added should be merged together. You don't need to modify intervals in place; 
just build and return the result.

Two intervals are considered overlapping if they share any common time, 
including if one ends exactly when another begins (e.g., [1,4] and [4,7] overlap and should be merged into [1,7]).

Input:

intervals = [[1,3],[6,9]]
newInterval = [2,5]
Output:

[[1,5],[6,9]]
Explanation: The new interval [2,5] overlaps with [1,3], so they are merged into [1,5].

Input:

intervals = [[1,2],[3,5],[6,7],[8,10]]
newInterval = [5,6]
Output:

[[1,2],[3,7],[8,10]]
Explanation: The new interval [5,6] touches [3,5] and [6,7], so all three are merged into [3,7].
'''
intervals = [[1,3],[6,9]]
newInterval = [2,5]

def insertIntervals(intervals, newInterval):
    merged = []
    i = 0
    n = len(intervals)
    #Check if last index of current arr is less than first index of new arr
    while i < n and intervals[i][1] < newInterval[0]:
        # add current arr
        merged.append(intervals[i])
        i += 1
    # Check if first index of current arr is less than or equal too last index of new arr
    while i < n and intervals[i][0] <= newInterval[1]:
        #
        newInterval[0] = min(intervals[i][0], newInterval[0])
        #
        newInterval[1] = max(intervals[i][1], newInterval[1])
        i += 1
    merged.append(newInterval)
    for j in range(i, n):
        merged.append(intervals[j])
    return merged
    
ans = insertIntervals(intervals,newInterval)

print(ans)