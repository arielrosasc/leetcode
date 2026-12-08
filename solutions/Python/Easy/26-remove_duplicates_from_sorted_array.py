class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0

        for i in range(len(nums)):
            if nums[i] not in nums[:k]:
                nums[k] = nums[i]
                k += 1

        return k + 1


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 1, 2], 2),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], 5),
        ([1], 1),
        ([1, 2], 2)
    ]

    for nums, expected in test_cases:
        result = solution.removeDuplicates(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")