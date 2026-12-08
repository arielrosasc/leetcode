class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        numsr = sorted(nums)
        cuenta = {}
        ans = []

        for i, v in enumerate(numsr):
            if v not in cuenta:
                cuenta[v] = i

        for v in nums:
            ans.append(cuenta[v])

        return ans


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([8, 1, 2, 2, 3], [4, 0, 1, 1, 3]),
        ([6, 5, 4, 8], [2, 1, 0, 3]),
        ([7, 7, 7, 7], [0, 0, 0, 0]),
        ([1], [0])
    ]

    for nums, expected in test_cases:
        result = solution.smallerNumbersThanCurrent(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")