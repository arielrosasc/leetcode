class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            r = i + 1
            l = i - 1

            if n == 0:
                return True

            if flowerbed[i] == 0 and (l < 0 or flowerbed[l] == 0) and (r >= len(flowerbed) or flowerbed[r] == 0):
                flowerbed[i] = 1
                n -= 1

            if n == 0:
                return True

        return False

if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 0, 0, 0, 1], 1, True),
        ([1, 0, 0, 0, 1], 2, False),
        ([0], 1, True),
        ([1], 1, False),
        ([0, 0], 2, False),
        ([0, 0], 1, True)
    ]

    for flowerbed, n, expected in test_cases:
        result = solution.canPlaceFlowers(flowerbed.copy(), n)

        assert result == expected, (
            f"Failed: input=({flowerbed}, {n}), expected={expected}, got={result}"
        )

        print(f"Input:    ({flowerbed}, {n})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")
            