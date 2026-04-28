"""
A city has rescue drones deployed across the city to respond to emergencies. Each drone is parked at a specific coordinate on the map. 
An emergency occurs anywhere in the city. Depending on the severity of the emergency the number of drones dispatched will vary.
 Find the closest drones to dispatch.

Given these variables:
drones - array of coordinates (x, y) where drones are
emergency - coordinate (x, y) where the emergency is
k - number of drones to dispatch

drones = [[1, 2], [1, 3], [2, 4], [2, 6]]
[(1, 1, 2), (1.5, 1, 3), (2, 2, 4), (3, 2, 6)]
emergency = [1, 1]
k = 2

[ (-1.5, (2, 4)), (-1, (1, 2))]

[(2, 4), (1, 2)]
"""

import heapq
def closest_drones(drones: list[list[int]], emergency: list[int], k: int):
    ex, ey = emergency

    heap = []
    # time O(n log k + k) = O(n log k)
    # space O(k + k) => O(k)
    for x, y in drones: # O(n)
        distance = (x - ex) ** 2 + (y - ey) ** 2

        heapq.heappush(heap, (-distance, (x, y))) # O(log k)

        if len(heap) > k:
            heapq.heappop(heap)

    
    result = []# O(k)

    while heap: # O(k)
        result.append(heapq.heappop(heap)[1])

    return result

# time O(n) - avg O(n^ 2) -worst
# space O(1)
def _quickpick(drones, emergency, k, left, right):
    if left >= right :
        return
    idx = left
    dist = (drones[idx][0] - emergency[0]) ** 2 + (drones[idx][1] - emergency[1]) ** 2

    drones[idx], drones[right] = drones[right], drones[idx]
    loc = left
    for i in range (left, right):
        dist_point = (drones[i][0] - emergency[0]) ** 2 + (drones[i][1] - emergency[1]) ** 2
        if dist_point <= dist:
            drones[i], drones[loc] = drones[loc], drones[i]
            loc += 1

    drones[loc], drones[right] = drones[right], drones[loc]  

    if loc == k:
        return
    elif loc < k:
        _quickpick(drones, emergency, k, loc + 1, right)
    else:
        _quickpick(drones, emergency, k, left, loc - 1)




def closest_drones_better(drones: list[list[int]], emergency: list[int], k: int):
    _quickpick(drones, emergency, k, 0 , len(drones) - 1)
    return drones[:k]
print(closest_drones([[1, 2], [4, 5], [-100, -200], [2, 6]], [1, 1], 2))
print(closest_drones_better([[1, 2], [4, 5], [-100, -200], [2, 6]], [1, 1], 2))