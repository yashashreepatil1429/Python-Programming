class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


# Input
nums = [2, 7, 11, 15]
target = 9

# Create object
obj = Solution()

# Call the function
output = obj.twoSum(nums, target)

# Print output
print("Input:", nums)
print("Target:", target)
print("Output:", output)

# Expected output:
# Input: [2, 7, 11, 15]
# Target: 9
# Output: [0, 1]
