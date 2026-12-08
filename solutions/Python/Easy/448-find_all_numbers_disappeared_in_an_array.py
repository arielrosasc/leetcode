class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        visto = set(nums)
        n = len(nums)
        ans = []

        for i in nums:
            if i not in visto:
                ans.append(i)

        for i in range(1, n + 1):
            if i not in visto:
                ans.append(i)

        return ans


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([4, 3, 2, 7, 8, 2, 3, 1], [5, 6]),
        ([1, 1], [2]),
        ([1], []),
        ([2, 2], [1])
    ]

    for nums, expected in test_cases:
        result = solution.findDisappearedNumbers(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")