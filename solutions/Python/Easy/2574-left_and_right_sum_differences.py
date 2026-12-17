class Solution:
    def leftRigthDifference(self, nums: list[int]) -> list[int]:
        n = len(nums)
        left_sum = [0] * n
        right_sum = [0] * n
        ans = [0] * n

        for i in range(1, n):
            left_sum[i] = left_sum[i - 1] + nums[i - 1]

        for i in range(n - 2, -1, -1):
            right_sum[i] = right_sum[i + 1] + nums[i + 1]

        for i in range(n):
            ans[i] = abs(left_sum[i] - right_sum[i])

        return ans

    
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([10, 4, 8, 3], [15, 1, 11, 22]),
        ([1], [0]),
        ([0, 0, 0], [0, 0, 0])
    ]

    for nums, expected in test_cases:
        result = solution.leftRigthDifference(nums.copy())

        assert result == expected, (
            f"Failed: input=({nums}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")