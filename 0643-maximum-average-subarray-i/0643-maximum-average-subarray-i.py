class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        curr = sum(nums[:k])
        mx = curr
        for i in range(k, len(nums)):
            curr -= nums[i - k]
            curr += nums[i]
            mx = max(curr, mx)
        return mx / k