class Solution:
    def rob(self, nums):
        take = skip = 0
        for x in nums:
            take, skip = skip + x, max(take, skip)
        return max(take, skip)

# Get input and solve
nums = list(map(int, input().split()))
solution = Solution()
result = solution.rob(nums)
print(result)