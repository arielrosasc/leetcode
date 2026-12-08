class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_count = 0
        current_count = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                current_count += 1
            else:
                current_count = 0

            if current_count > max_count:
                max_count = current_count


        return (max_count)


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 1, 0, 1, 1, 1], 3),
        ([1, 0, 1, 1, 0, 1], 2),
        ([0], 0),
        ([1], 1)
    ]

    for nums, expected in test_cases:
        result = solution.findMaxConsecutiveOnes(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")

    