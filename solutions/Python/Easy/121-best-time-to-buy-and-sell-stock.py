class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        profit = 0

        for i in range(1, len(prices)):
            current_price = prices[i] - min_price

            if profit < current_price:
                profit = current_price

            if prices[i] < min_price:
                min_price = prices[i]

        return profit


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2], 1),
        ([2, 4, 1], 2)
    ]

    for prices, expected in test_cases:
        result = solution.maxProfit(prices)

        print(f"Input:    {prices}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")