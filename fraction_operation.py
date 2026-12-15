
import math

class Solution:
    def fractionAddition(self, expression: str) -> str:

        numerator = 0
        denominator = 1

        i = 0

        while i < len(expression):

            sign = 1

            if expression[i] == '-':
                sign = -1
                i += 1

            elif expression[i] == '+':
                i += 1

            # Read numerator
            start = i
            while expression[i].isdigit():
                i += 1

            num = int(expression[start:i]) * sign

            # Skip '/'
            i += 1

            # Read denominator
            start = i
            while i < len(expression) and expression[i].isdigit():
                i += 1

            den = int(expression[start:i])

            # Add fractions
            numerator = numerator * den + num * denominator
            denominator = denominator * den

            # Simplify
            gcd = math.gcd(abs(numerator), denominator)

            numerator //= gcd
            denominator //= gcd

        return f"{numerator}/{denominator}"
