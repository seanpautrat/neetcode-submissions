class Solution:
    def isPalindrome(self, s: str) -> bool:
        real = ''
        for i in s:
            if i.isalpha() or i.isdigit():
                real += i.lower()
        L, R = 0, len(real) -1
        while L < R:
            if real[L] != real[R]:
                return False
            L += 1
            R -= 1
        return True