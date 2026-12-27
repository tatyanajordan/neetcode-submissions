class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        memory = set(nums) 
        longest = 0 
        for n in memory:
            if n - 1 not in memory:
                count = 1
                while n + count in memory:
                    count += 1
                longest = max(longest, count)
        return longest