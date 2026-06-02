## Implement binary search from scratch. Then solve 'Search Insert Position' on LeetCode
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
def searchInsert(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return left
nums = [1,2,4,5]
print(searchInsert(nums, 5))
print(searchInsert(nums, 0))
print(searchInsert(nums, 6))
print(searchInsert(nums, 3))
        


