class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            d[i] = 1 + d.get(i,0)
        out = []
        for j in range(k):
            m = max(d, key=d.get)
            out.append(m)
            del d[m]
        return out





