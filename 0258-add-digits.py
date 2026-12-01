# 258. Add Digits
# https://leetcode.com/problems/add-digits/
#
# Repeatedly sum the digits of num until one digit remains.
# Digital root: for num > 0 the answer is 1 + (num - 1) % 9, and 0 for num == 0.
# Time: O(1), Space: O(1)


class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        return 1 + (num - 1) % 9
