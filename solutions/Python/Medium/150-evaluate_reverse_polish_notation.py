class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for token in tokens:
            if token in ["+", "-", "*", "/"]:
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b)
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))
            else:
                stack.append(int(token))

        return stack[0]


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (["2", "1", "+", "3", "*"], 9),
        (["4", "13", "5", "/", "+"], 6),
        (["10", "6", "9", "3", "/", "-", "*"], 30),
        (["2", "1", "+", "3", "*"], 9),
        (["4", "13", "5", "/", "+"], 6),
        (["10", "6", "9", "3", "/", "-", "*"], 30)
    ]

    for tokens, expected in test_cases:
        result = solution.evalRPN(tokens.copy())

        assert result == expected, (
            f"Failed: input=({tokens}), expected={expected}, got={result}"
        )

        print(f"Input:    ({tokens})")
        print(f"Output:   {result}")
        print(f"Expected: {expected}")
        print("-" * 40)

    print(f"All {len(test_cases)} test cases passed!")

    