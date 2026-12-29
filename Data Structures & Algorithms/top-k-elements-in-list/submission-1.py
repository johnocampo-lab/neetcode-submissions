class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counter = {}

        for num in nums:
            counter[num] = 1 + counter.get(num, 0)

        buckets = [[] for _ in range(len(nums) + 1)]

        for num, occurence in counter.items():
            buckets[occurence].append(num)

        topK = []

        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                topK.append(num)
                if len(topK) == k:
                    return topK

            


            







        