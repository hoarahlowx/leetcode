class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        curr = sum(nums[:k])
        mx = curr + 0
        for i in range(k, len(nums)):
            print(f'{i-k}-{i}')
            curr -= nums[i - k]
            curr += nums[i]
            mx = max(curr, mx)
        return max(curr, mx) / k