class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        a = ''
        c = 0
        while len(a) < len(s):
            if c >= len(words): return False
            a += words[c]
            c += 1
        print(a)
        if a == s:
            return True
        return False