class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        ps = []
        suma = 0

        for i in range(len(nums)):
            suma += nums[i]
            ps.append(suma)

        return ps


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4], [1, 3, 6, 10]),
        ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
        ([3, 1, 2, 10, 1], [3, 4, 6, 16, 17])
    ]

    for nums, expected in test_cases:
        result = solution.runningSum(nums.copy())

        assert result == expected, (
            f"Failed: input=({nums}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")


    