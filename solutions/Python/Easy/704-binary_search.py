class Solution:
    def binarySearch(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 4, 5], 3, 2),
        ([1, 2, 3, 4, 5], 6, -1),
        ([1], 1, 0),
        ([1], 0, -1),
        ([-5, -3, -1, 0, 2], -3, 1)
    ]

    for nums, target, expected in test_cases:
        result = solution.binarySearch(nums, target)

        assert result == expected, (
            f"Failed: input={nums}, target={target}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Target:   {target}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")