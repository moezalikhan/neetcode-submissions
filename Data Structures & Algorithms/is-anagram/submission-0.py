class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
          # First Check the length if they're not equal return false
        if len(s) != len(t):
            return False

        hmapS, hmapT = {}, {}
        for i in range(len(s)):
            hmapS[s[i]] = 1 + hmapS.get(s[i], 0)
            hmapT[t[i]] = 1 + hmapT.get(t[i], 0)

        for i in hmapS:
            if hmapS[i] != hmapT.get(i,0):
                return False
        return True