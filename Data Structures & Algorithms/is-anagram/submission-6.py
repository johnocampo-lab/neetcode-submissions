from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) == len(t):

            countS = {}
            countT = {}

            for i in range (len(s)):
                countS[s[i]] = 1 + countS.get(s[i], 0)
                countT[t[i]] = 1 + countT.get(t[i], 0)

            if countS == countT:
                return True
            else:
                return False
        else:
            return False



