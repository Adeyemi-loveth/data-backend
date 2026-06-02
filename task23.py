###Task: Solve 'Contains Duplicate', 'Group Anagrams', 'Top K Frequent Elements'. Focus on choosing the right data structure
def containsDuplicate(nums):
    return len(nums) != len(set(nums))

print(containsDuplicate([1,2,3,1]))

from collections import defaultdict
def groupAnagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        key = "".join(sorted(s))
        groups[key].append(s)
    return list(groups.values())
print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))

from collections import Counter
def topKFrequent(nums, k):
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]
    for val, freq in count.items():
        buckets[freq].append(val)
    res = []
    for i in range(len(buckets) -1, 0, -1 ):
        for n in buckets[i]:
            res.append(n)
            if len(res) == k:
                return res
print(topKFrequent([1,1,1,2,2,3], k=2))
            
