class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        c = m * n
        left = 0
        right = c - 1

        while left <= right:
            mid = (left + right) // 2
            row = mid // n
            col = mid % n

            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                left = mid + 1
            else:
                right = mid - 1

        return False        


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3, True),
        ([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13, False),
        ([[1]], 1, True),
        ([[1]], 0, False),
        ([[1], [3], [5]], 3, True)
    ]

    for matrix, target, expected in test_cases:
        result = solution.searchMatrix(matrix.copy(), target)

        assert result == expected, (
            f"Failed: input=({matrix}, {target}), expected={expected}, got={result}"
        )

        print(f"Input:    ({matrix}, {target})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")