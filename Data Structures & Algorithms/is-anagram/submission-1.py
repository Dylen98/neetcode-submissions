class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s = sorted(s)
        t = sorted(t)
        anagram = True

        for i in range(len(s)):
            if s[i] != t[i]:
                anagram =  False
                break
        return anagram