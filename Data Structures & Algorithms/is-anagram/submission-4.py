class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0 for _ in range(26)]
        # 1. sort and compare - O(nlogn), O(1)
        # 2. get count and compare = O(n), O(n)
        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1
        return min(count) == max(count) == 0
