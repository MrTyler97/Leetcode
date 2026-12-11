'''
You are analyzing the performance of a dual cache system that processes n service requests.

For each request i:
- payloadSize[i] is the size of the request.
- cacheA[i] = 1 if cache A can serve request i, otherwise 0.
- cacheB[i] = 1 if cache B can serve request i, otherwise 0.

You want to select a subset of requests such that:
- Cache A can serve at least minThreshold of the selected requests.
- Cache B can serve at least minThreshold of the selected requests.

Among all such valid subsets, you must find the one with the minimum possible sum of payload sizes.

Return:
- the minimum sum of payload sizes of such a subset, or
- -1 if no such subset exists.

Example 1
Suppose n = 6, payloadSize = [10, 8, 12, 4, 5, 25], cacheA = [1, 0, 1, 1, 0, 1], cacheB = [1, 0, 1, 0, 1, 1], and minThreshold = 3.
Output: 31

'''

n = 6
payloadSize = [10, 8, 12, 4, 5, 25] 
cacheA = [1, 0, 1, 1, 0, 1] 
cacheB = [1, 0, 1, 0, 1, 1]
minThreshold = 3

def minPayload(payloadSize, cacheA, cacheB, minThreshold):
    both = []
    a = []
    b = []
    # Zip - is an iterator of tuples where an item in each passed iterator is paired together
    for p, cachea, cacheb in zip(payloadSize, cacheA, cacheB):
        # add data to each respective arr
        if a and b:
            both.append(p)
        elif a: 
            a.append(cachea)
        elif b:
            b.append(cacheb)
    # Step 2: sort each group cheapest-first and build prefix sums.
    # pre[i] = total size of the i cheapest items in that group.
    # Example: [4, 7, 9] -> [0, 4, 11, 20]
    def prefix(arr):
        arr.sort()
        pre = [0]
        for x in arr:
            pre.append(pre[-1] + x)
        return pre

    preBoth = prefix(both)
    preA = prefix(onlyA)
    preB = prefix(onlyB)

    m = minThreshold
    best = float('inf')

    # Step 3: try every k = how many "Both" requests we take.
    # k is our own variable, not from the problem. Once k is
    # fixed, everything else is forced.
    for k in range(len(both) + 1):
        # The k Both requests already count toward A and B,
        # so each cache still needs (m - k) more. Never below 0.
        need = max(0, m - k)

        # Not enough A-only or B-only requests to cover the rest?
        # Then this k can't work, so skip it.
        # (preA has len(onlyA) + 1 entries, hence "<" not "<=")
        if need >= len(preA) or need >= len(preB):
            continue

        # Total = k cheapest Both + need cheapest A-only
        #       + need cheapest B-only
        cost = preBoth[k] + preA[need] + preB[need]
        best = min(best, cost)

    # Step 4: if no k worked, no valid subset exists.
    return best if best != float('inf') else -1