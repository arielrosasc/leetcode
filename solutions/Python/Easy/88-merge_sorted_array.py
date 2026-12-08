class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1 = m - 1
        p2 = n - 1
        p3 = m + n - 1

        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[p3] = nums1[p1]
                p1 -= 1
            else:
                nums1[p3] = nums2[p2]
                p2 -= 1
            p3 -= 1

        return nums1


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3, [1, 2, 2, 3, 5, 6]),
        ([1], 1, [1], 0, [1]),
        ([0], 0, [1], 1, [1])
    ]

    for nums1, m, nums2, n, expected in test_cases:
        result = solution.merge(nums1.copy(), m, nums2.copy(), n)

        assert result == expected, (
            f"Failed: input=({nums1}, {m}, {nums2}, {n}), expected={expected}, got={result}"
        )

        print(f"Input:    ({nums1}, {m}, {nums2}, {n})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")