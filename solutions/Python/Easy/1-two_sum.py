class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        visto = {}

        for i, num in enumerate(nums):
            c = target - num
            if c in visto:
                return [visto[c], i]
            visto[num] = i

        return []


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1])
    ]

    for nums, target, expected in test_cases:
        result = solution.twoSum(nums.copy(), target)

        assert result == expected, (
            f"Failed: input=({nums}, {target}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums}, {target})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")