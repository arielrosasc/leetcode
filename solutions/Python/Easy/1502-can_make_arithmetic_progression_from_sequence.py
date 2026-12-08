class Solution:
    def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
        sn = sorted(arr)
        secuencia = sn[1] - sn[0]

        for i in range(len(sn) - 1):
            if sn[i + 1] - sn[i] != secuencia:
                return False
        return True


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([3, 5, 1], True),
        ([1, 2, 4], False),
        ([7, 3, 5], True),
        ([1, 3, 5, 7], True),
        ([1, 2, 3, 5], False)
    ]

    for arr, expected in test_cases:
        result = solution.canMakeArithmeticProgression(arr)

        assert result == expected, (
            f"Failed: input={arr}, expected={expected}, got={result}"
        )

        print(f"Input:    {arr}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")