class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = dict()
        for ch in s:
            if ch not in count:
                count[ch] = 0
            count[ch] += 1
        for ch in t:
            if ch not in count or count[ch] == 0:
                return False
            count[ch] -= 1
        return sum(count.values()) == 0