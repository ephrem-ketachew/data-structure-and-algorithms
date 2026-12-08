class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digit_sum = square_sum = 0
        for digit in str(n):
            digit = int(digit)
            digit_sum += digit
            square_sum += digit * digit

        return square_sum - digit_sum >= 50