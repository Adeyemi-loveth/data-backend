##Solve 'Two Sum' and 'Valid Anagram' on LeetCode. Implement both brute force AND hash map solutions

##TWO SUM
from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_dict:
                return[num_dict[complement], i]
            
            num_dict[num] = i

        return[]

solution = Solution()
result = solution.twoSum([3,4,5,6], 7)
print(result)









##VALID ANAGRAM
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count_s, count_t = {}, {}
        for i in range(len(s)):
            count_s[s[i]] = 1 + count_s.get(s[i], 0)
            count_t[t[i]] = 1 + count_t.get(t[i], 0)

        return count_s == count_t

solution = Solution()  
result = solution.isAnagram("act", "cat")
print(result)


        