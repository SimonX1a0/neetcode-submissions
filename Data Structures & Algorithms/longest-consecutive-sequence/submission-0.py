class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        elements = set(nums)
        res = 0
        for n in nums:
            if n-1 not in elements:
                length = 1
                temp = n+1
                while temp in elements:
                    temp += 1
                    length += 1
                res = max(length, res)
        return res

        