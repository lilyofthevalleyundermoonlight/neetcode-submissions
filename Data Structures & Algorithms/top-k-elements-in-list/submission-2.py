class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        ans = []
        for key, value in sorted(counts.items(), key=lambda x:-x[1]):
            if k == 0:
                return ans
            ans.append(key)
            k -= 1
        return ans