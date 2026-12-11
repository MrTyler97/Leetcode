'''
Write a function to return the minimum number of intervals that must be removed from a given array intervals, 
where intervals[i] consists of a starting point starti and an ending point endi, to ensure that the remaining 
intervals do not overlap. Intervals that only touch at their endpoints are not considered overlapping (e.g., [2,5] and [5,7] do not overlap).

Input:

intervals = [[1,3],[5,8],[4,10],[11,13]]
Output:

1
Explanation: Removing the interval [4,10] leaves all other intervals non-overlapping.
'''
intervals = [[1,3],[5,8],[4,10],[11,13]]

def nonOverlappingIntervals(intervals: list[list[int]]) -> int:
    intervals.sort(key=lambda x: x[1])
    end = 1
    start = 0
    counter = 0
    
    for i in range(1, len(intervals)):
        # End index of first array greater than begining of next  
        if intervals[i-1][end] > intervals[i][start]:
             counter += 1
         # end index is less than or equal to next
        if  intervals[i-1][end] <= intervals[i][start]:
            continue
    return counter

def nonOverlappingIntervals2(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    #Start at first arr end 
    end = intervals[0][1]
    count = 1
    for i in range(1, len(intervals)):
        #if start greater or equal to end  update end
        if intervals[i][0] >= end:
            end = intervals[i[1]]
            count +=1
    return len(intervals) - count
ans = nonOverlappingIntervals(intervals)
print(ans)