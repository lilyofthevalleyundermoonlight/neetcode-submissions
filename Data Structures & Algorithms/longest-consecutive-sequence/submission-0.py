class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ints = set(nums)
        best = 0
        for num in ints:
            if num - 1 in ints:
                continue
            count = 1
            while num + count in ints:
                count += 1
            best = max(best, count)
        return best