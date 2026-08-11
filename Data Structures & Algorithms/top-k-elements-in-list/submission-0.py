class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countmap = {}
        for n in nums:
            countmap[n] = 1 + countmap.get(n,0)
        
        arr = []
        for n, c in countmap.items():
            arr.append([c,n])
        arr.sort()

        res = []
        while len(res) < k:
            res.append(arr.pop()[1])
        return res