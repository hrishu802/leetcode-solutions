class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        def f(n):
            if n == 1:
                return True
            if n <= 0 or n % 2 != 0:
                return False

            return f(n//2)

        return f(n)
