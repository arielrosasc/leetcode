class Solution:
    def romanToInt(self, s: str) -> int:
        mapa = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }

        suma = 0

        for i in range(len(s)):
            if i < len(s) - 1 and mapa[s[i]] < mapa[s[i + 1]]:
                suma -= mapa[s[i]]
            else:
                suma += mapa[s[i]]

        return suma


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("III", 3),
        ("IV", 4),
        ("IX", 9),
        ("LVIII", 58),
        ("MCMXCIV", 1994)
    ]

    for s, expected in test_cases:
        result = solution.romanToInt(s)

        assert result == expected, (
            f"Failed: input={s}, expected={expected}, got={result}"
        )

        print(f"Input:    {s}")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")