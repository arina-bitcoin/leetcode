class Solution:
    def isHappy(self, n: int) -> bool:
        while n not in [1, 4]:
            next_n = 0
            while n:
                digit = n % 10
                next_n += digit ** 2
                n //= 10
            n = next_n
        return n == 1