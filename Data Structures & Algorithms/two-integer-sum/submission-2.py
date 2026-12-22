class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in prevMap:
                if i < prevMap[diff]:
                    return [i, prevMap[diff]]
                else:
                    return [prevMap[diff], i]
            else:
                prevMap[num] = i




