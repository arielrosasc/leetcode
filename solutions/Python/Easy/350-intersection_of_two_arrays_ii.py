class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        r = []

        for i in nums1:
            if i in nums2:
                r.append(i)
                nums2.remove(i)

        return r


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 2, 1], [2], [2]),
        ([1, 2, 2, 1], [2, 2], [2, 2]),
        ([4, 9, 5], [9, 4, 9, 8, 4], [4, 9]),
        ([1, 2, 3], [4, 5, 6], []),
        ([1, 1, 1], [1], [1])
    ]

    for nums1, nums2, expected in test_cases:
        result = solution.intersection(nums1.copy(), nums2.copy())

        assert result == expected, (
            f"Failed: input=({nums1}, {nums2}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums1}, {nums2})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")