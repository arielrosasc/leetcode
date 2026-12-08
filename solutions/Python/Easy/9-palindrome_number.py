class Solution:
    def isPalindrome(self, x: int) -> bool:
        if (str(x)[::-1] == str(x)):
            return True
        return False


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (121, True),
        (-121, False),
        (10, False),
        (12321, True),
        (0, True)
    ]

    for x, expected in test_cases:
        result = solution.isPalindrome(x)

        assert result == expected, (
            f"Failed: input={x}, expected={expected}, got={result}"
        )

        print(f"Input:    {x}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")