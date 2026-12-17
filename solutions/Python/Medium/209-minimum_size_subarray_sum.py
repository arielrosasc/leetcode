class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        suma = 0
        left = 0
        min_len = float("inf")

        for i in range(len(nums)):
            suma += nums[i]

            while suma >= target:
                tam_act = i - left + 1
                min_len = min(min_len, tam_act)
                suma -= nums[left]
                left += 1

        return (min_len if min_len != float("inf") else 0)


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (7, [2, 3, 1, 2, 4, 3], 2),
        (4, [1, 4, 4], 1),
        (11, [1, 1, 1, 1, 1, 1, 1, 1], 0),
        (15, [5, 1, 3, 5, 10, 7, 4, 9, 2], 2)
    ]

    for target, nums, expected in test_cases:
        result = solution.minSubArrayLen(target, nums.copy())

        assert result == expected, (
            f"Failed: input=({target}, {nums}), expected={expected}, got={result}"
        )

        print(f"Input:    ({target}, {nums})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")

    