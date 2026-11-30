class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.defaultdict(int)
        for num in nums:
            count[num] += 1
        freq_map = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            if freq > 0:
                freq_map[freq].append(num)
        ans = []
        for i in range(len(freq_map)-1,-1,-1):
            for n in freq_map[i]:
                ans.append(n)
            if len(ans) == k:
                return ans
        return ans