class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t = sorted(list(t))
        s = sorted(list(s))
        if t==s:
            return True
        else:
            return False