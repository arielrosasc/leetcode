
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        max_num = 0

        for i in range(len(nums)):
            if nums[i] not in count:
                count[nums[i]] = 1
            count[nums[i]] += 1

        max_count = max(count.values())

        for k, v in count.items():
            if v == max_count:
                return k


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([6, 5, 5], 5),
        ([1], 1)
    ]

    for nums, expected in test_cases:
        result = solution.majorityElement(nums)

        print(f"Input:    {nums}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print(f"Status:   {'PASSED' if result == expected else 'FAILED'}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases executed!")
