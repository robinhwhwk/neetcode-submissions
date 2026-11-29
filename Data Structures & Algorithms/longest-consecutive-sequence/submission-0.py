class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniques = set(nums)
        longest = 0
        for num in nums:
            length = 0
            if num - 1 not in uniques:
                while num in uniques:
                    num += 1
                    length += 1
            longest = max(longest, length)
        return longest

    


                
