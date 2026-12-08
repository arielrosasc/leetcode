class Solution:
    def finErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        total = n * (n + 1) // 2
        real = sum(nums)

        visto = set()
        doble = 0

        for i in nums:
            if i in visto:
                doble = i
            else:
                visto.add(i)

        falta = total - (real - doble)
        return ([doble, falta])


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 2, 4], [2, 3]),
        ([1, 1], [1, 2]),
        ([2, 2], [2, 1]),
        ([3, 2, 3, 4, 6, 5], [3, 1])
    ]

    for nums, expected in test_cases:
        result = solution.finErrorNums(nums)

        assert result == expected, (
            f"Failed: input={nums}, expected={expected}, got={result}"
        )

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")