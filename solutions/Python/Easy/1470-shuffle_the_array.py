class Solution:
    def shuffle(self, nums: list[int], n: int) -> list[int]:
        izq = nums[:n]
        der = nums[n:]
        i = 0
        ans = []

        while i < len(der):
            ans.append(izq[i])
            ans.append(der[i])
            i += 1

        return ans


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([2, 5, 1, 3, 4, 7], 3, [2, 3, 5, 4, 1, 7]),
        ([1, 2, 3, 4, 4, 3, 2, 1], 4, [1, 4, 2, 3, 3, 2, 4, 1]),    
        ([1, 1, 2, 2], 2, [1, 2, 1, 2]),
    ]

    for nums, n, expected in test_cases:
        result = solution.shuffle(nums.copy(), n)

        assert result == expected, (
            f"Failed: input=({nums}, {n}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums}, {n})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")
    