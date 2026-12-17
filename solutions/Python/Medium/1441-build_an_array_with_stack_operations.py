class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        ans = []
        j = 0

        for i in range(1, n + 1):
            if j == len(target):
                break

            if target[j] == i:
                ans.append("Push")
                j += 1
            else:
                ans.append("Push")
                ans.append("Pop")

        return ans


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 3], 3, ["Push", "Push", "Pop", "Push"]),
        ([1, 2, 3], 3, ["Push", "Push", "Push"]),
        ([1, 2], 4, ["Push", "Push"]),
        ([2, 3, 4], 4, ["Push", "Pop", "Push", "Push", "Push"])
    ]

    for target, n, expected in test_cases:
        result = solution.buildArray(target.copy(), n)

        assert result == expected, (
            f"Failed: input=({target}, {n}), expected={expected}, got={result}"
        )

        print(f"Input:    ({target}, {n})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")