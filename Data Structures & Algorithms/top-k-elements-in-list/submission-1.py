class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = {}
        f = [[] for _ in range(len(nums)+ 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for n, c in count.items():
            f[c].append(n)

        r = []
        for i in range(len(f) - 1, -1, -1):
            for n in f[i]:
                r.append(n)
                if len(r) == k:
                    return r