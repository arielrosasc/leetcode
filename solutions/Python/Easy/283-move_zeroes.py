class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = 0
        j = 1

        while i < j and j < len(nums):
            if nums[i] == 0 and nums[j] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j += 1
            elif nums[i] != 0:
                i += 1
                j += 1
            else:
                j += 1


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([0, 0, 1], [1, 0, 0])
    ]

    for nums, expected in test_cases:
        solution.moveZeroes(nums)

        assert nums == expected, (
            f"Failed: input={nums}, expected={expected}, got={nums}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {nums}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")