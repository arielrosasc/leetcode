class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = 0
        right = len(nums) - 1
        start = -1
        end = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                start = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                end = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return [start, end]


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1]),
        ([1], 1, [0, 0]),
        ([2, 2], 2, [0, 1])
    ]

    for nums, target, expected in test_cases:
        result = solution.searchRange(nums.copy(), target)

        assert result == expected, (
            f"Failed: input=({nums}, {target}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums}, {target})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")