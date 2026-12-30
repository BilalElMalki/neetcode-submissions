import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        s = s.translate(str.maketrans("", "", string.punctuation))
        s = s.lower()
        L, R = 0, len(s) - 1
        while L < R:
            if s[L] != s[R] and s.isalnum():
                return False
            L += 1
            R -= 1
        return True 