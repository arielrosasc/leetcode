class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapa = {")": "(", "}": "{", "]": "["}

        for i in range(len(s)):
            if s[i] in mapa:
                if not stack or stack[-1] != mapa[s[i]]:
                    return False
                stack.pop()
            else:
                stack.append(s[i])

        return len(stack) == 0


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("", True),
        ("(((((((", False)
    ]

    for s, expected in test_cases:
        result = solution.isValid(s)

        assert result == expected, (
            f"Failed: input={s}, expected={expected}, got={result}"
        )

        print(f"Input:    {s}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")