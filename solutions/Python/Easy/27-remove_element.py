class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1

        return k


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([3, 2, 2, 3], 3, 2),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2, 5),
        ([1], 1, 0),
        ([1, 2], 1, 1)
    ]

    for nums, val, expected in test_cases:
        result = solution.removeElement(nums, val)

        assert result == expected, (
            f"Failed: input={nums}, val={val}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Value:    {val}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")