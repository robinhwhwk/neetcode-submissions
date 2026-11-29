class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0 for _ in range(26)]
        # 1. sort and compare - O(nlogn), O(1)
        # 2. get count and compare = O(n), O(n)
        for ch in s:
            count[ord(ch) - ord('a')] += 1
        for ch in t:
            count[ord(ch) - ord('a')] -= 1
        return min(count) == max(count) == 0
