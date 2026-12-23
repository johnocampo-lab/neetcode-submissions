class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Dictionary of each nums occurence
        counts = {}
        for num in nums:
            counts[num] = 1 + counts.get(num, 0)

        # Now we need buckets to put them in, we must assume a size of len(nums) + 1 
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, occurences in counts.items():
            buckets[occurences].append(num)

        topK = []

        for occurences in range(len(buckets) - 1, 0, -1):
            for num in buckets[occurences]:
                topK.append(num)
                if len(topK) == k:
                    return topK




        