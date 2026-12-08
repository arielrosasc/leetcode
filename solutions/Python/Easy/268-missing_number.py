class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        visto = set(nums)
        n = len(nums)

        if n not in visto:
            return n

        for i in range(n):
            if i not in visto:
                return i

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([3, 0, 1], 2),
        ([0, 1], 2),
        ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
        ([0], 1)
    ]

    for nums, expected in test_cases:
        result = solution.missingNumber(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")