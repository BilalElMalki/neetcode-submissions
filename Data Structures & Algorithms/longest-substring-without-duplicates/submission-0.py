class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        counter = 0
        seen = set()
        L = 0
        for R in range(len(s)):
            while s[R] in seen:
                seen.remove(s[L])
                L += 1
            seen.add(s[R])
            counter = max(counter, R - L + 1)
        return counter