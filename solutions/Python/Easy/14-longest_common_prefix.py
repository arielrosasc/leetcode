class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        r = ""
        
        for i in range(len(strs[0])):
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or strs[j][i] != strs[0][i]:
                    return r
            r += strs[0][i]
        return r


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        (["interview", "internet", "internal"], "inter"),
        (["a"], "a"),
        (["ab", "a"], "a")
    ]

    for strs, expected in test_cases:
        result = solution.longestCommonPrefix(strs)

        print(f"Input:    {strs}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print(f"Status:   {'PASSED' if result == expected else 'FAILED'}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases executed!")