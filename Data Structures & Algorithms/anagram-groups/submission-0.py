class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # 1. sort each one, go through the list, add to list if same, create new if diff
        # 2. get dict for each (O(n)), have hash table keyed with dicts
        def getCounts(s):
            count = [0] * 26
            for ch in s:
                count[ord(ch) - ord('a')] += 1
            return count
        table = {}
        for s in strs:
            key = str(getCounts(s))
            if key in table:
                table[key].append(s)
            else:
                table[key] = [s]
        ans = []
        for key in table:
            ans.append(table[key])
        return ans