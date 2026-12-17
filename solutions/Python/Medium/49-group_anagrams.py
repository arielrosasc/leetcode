class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagrams = {}

        for s in strs:
            key = ''.join(sorted(s))
            if key not in anagrams:
                anagrams[key] = []
            anagrams[key].append(s)

        return list(anagrams.values())


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]),
        ([""], [[""]]),
        (["a"], [["a"]])
    ]

    for strs, expected in test_cases:
        result = solution.groupAnagrams(strs.copy())

        assert sorted([sorted(group) for group in result]) == sorted([sorted(group) for group in expected]), (
            f"Failed: input=({strs}), expected={expected}, got={result}"
        )

        print(f"Input:    ({strs})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")