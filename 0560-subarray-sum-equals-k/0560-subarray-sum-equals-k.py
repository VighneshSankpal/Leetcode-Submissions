class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        currSum = 0
        res = 0
        prefix_map = {0:1}

        for num in nums:
            currSum += num
            diff = currSum - k
            res += prefix_map.get(diff,0)

            prefix_map[currSum] = prefix_map.get(currSum,0)+1
        return res