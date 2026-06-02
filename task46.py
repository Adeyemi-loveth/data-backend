#Task: Solve 'Number of Islands' (grid DFS), 'Longest Substring Without Repeating Characters', 'Maximum Subarray

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid: return 0
        rows, cols = len(grid), len(grid[0])
        island_count = 0
        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == '0': return
            grid[r][c] = '0'
            for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]: dfs(r + dr, c + dc)
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    island_count += 1
                    dfs(r, c)
        return island_count

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_map = {}; left = max_len = 0
        for right, char in enumerate(s):
            if char in char_map and char_map[char] >= left:
                left = char_map[char] + 1
            char_map[char] = right
            max_len = max(max_len, right - left + 1)
        return max_len

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_so_far = current_max = nums[0]
        for i in range(1, len(nums)):
            current_max = max(nums[i], current_max + nums[i])
            max_so_far = max(max_so_far, current_max)
        return max_so_far
