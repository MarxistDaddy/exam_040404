def up(arr):
    p = arr[0]
    for i in range(len(arr)):
        if p <= arr[i]:
            p = arr[i]

    return p


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if 0 >= k or k > len(nums):
        return []
    
    arr = []
    for i in range(len(nums) + 1 - k):
        arr += [up(nums[i:i+k])]

    return arr


print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
print(sliding_window_maximum([1, 2, 3, 4, 5], 2))  # Expected: [2, 3, 4, 5]
print(sliding_window_maximum([5, 4, 3, 2, 1], 1))  # Expected: [5, 4, 3, 2, 1]
print(sliding_window_maximum([1, 2, 3], 3))  # Expected: [3]
print(sliding_window_maximum([1, 2, 3], 4))  # Expected: []
print(sliding_window_maximum([], 2))  # Expected: []
print(sliding_window_maximum([1, 2, 3], 0))  # Expected: []
