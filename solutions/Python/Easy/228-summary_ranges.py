
class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        result = []
        i = 0

        while i < len(nums):
            start = nums[i]

            while i < len(nums) - 1 and nums[i] + 1 == nums[i + 1]:
                i += 1

            if start == nums[i]:
                result.append(str(start))
            else:
                result.append(f"{start}->{nums[i]}")

            i += 1

        return result


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([0, 1, 2, 4, 5, 7], ["0->2", "4->5", "7"]),
        ([0, 2, 3, 4, 6, 8, 9], ["0", "2->4", "6", "8->9"]),
        ([], []),
        ([-1], ["-1"])
    ]

    for nums, expected in test_cases:
        result = solution.summaryRanges(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")
