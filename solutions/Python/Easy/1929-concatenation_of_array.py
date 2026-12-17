class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        for i in range(len(nums)):
            nums.append(nums[i])

        return nums

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 1], [1, 2, 1, 1, 2, 1]),
        ([1, 3, 2, 1], [1, 3, 2, 1, 1, 3, 2, 1]),
        ([0], [0, 0])
    ]

    for nums, expected in test_cases:
        result = solution.getConcatenation(nums.copy())

        assert result == expected, (
            f"Failed: input=({nums}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")