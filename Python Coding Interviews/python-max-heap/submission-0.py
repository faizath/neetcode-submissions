import heapq
from typing import List

def get_reverse_sorted(nums: List[int]) -> List[int]:
    result = [-1 * x for x in nums]
    heapq.heapify(result)
    return [-1 * heapq.heappop(result) for _ in range(len(result))]

# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
