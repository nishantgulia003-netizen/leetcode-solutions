# 263. Ugly Number
# https://leetcode.com/problems/ugly-number/
#
# An ugly number is a positive integer whose only prime factors are 2, 3 and 5.
# Divide out every factor of 2, 3 and 5; the number is ugly if 1 remains.
# Time: O(log n), Space: O(1)


class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        for p in (2, 3, 5):
            while n % p == 0:
                n //= p
        return n == 1
