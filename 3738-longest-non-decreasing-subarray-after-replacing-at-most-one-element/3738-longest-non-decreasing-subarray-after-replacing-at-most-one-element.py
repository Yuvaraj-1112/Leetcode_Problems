class Solution:
    def longestSubarray(self, nums: List[int]) -> int:

        n = len(nums)
        left, right = [1] * n,[1] * n

        for i in range(1,n):
            left[i] = left[i-1] + 1 if nums[i] >= nums[i-1] else 1

        for i in range(n-2,-1,-1):
            right[i] = right[i+1] + 1 if nums[i] <= nums[i+1] else 1

        ans = 1

        for i in range(n):
            if i > 0:
                ans = max(ans,left[i-1] + 1)

            if i < n-1:
                ans = max(ans,right[i+1] + 1)

            if 0  < i < n-1 and nums[i-1] <= nums[i+1]:
                ans = max(ans, left[i-1] + 1 + right[i+1])

        return ans
        