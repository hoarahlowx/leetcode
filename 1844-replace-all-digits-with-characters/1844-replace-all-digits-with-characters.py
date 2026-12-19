class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ''
        for i in range(len(s)):
            if s[i] in '0123456789':
                ans += chr(ord(s[i - 1]) + int(s[i]))
            else:
                ans += s[i]
        return ans