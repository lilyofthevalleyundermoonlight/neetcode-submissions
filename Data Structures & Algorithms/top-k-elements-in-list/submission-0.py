class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        buckets = [[] for _ in range(len(nums) + 1)]
        ans = []
        for num in nums:
            counts[num] += 1
        for key in counts:
            buckets[counts[key]].append(key)
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                ans.append(num)
                if len(ans) == k:
                    return ans