class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        a = set(nums)
        count = 0
        r = 0   

        for i in a:
            if i - 1 not in a:
                current_num = i
                count = 1

                while i + 1 in a:
                    i += 1
                    current_num += 1
                    count += 1

                r = max(r, count)

        return r


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 2, 0, 1], 3),
        ([9, 1, -3, 2, 4, 8, 3, -1, -2], 4),
        ([], 0)
    ]

    for nums, expected in test_cases:
        result = solution.longestConsecutive(nums.copy())

        assert result == expected, (
            f"Failed: input=({nums}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")