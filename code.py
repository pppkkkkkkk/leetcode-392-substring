class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        mCnt = 0
        j = 0
        for char in s:
            while j < len(t):
                if t[j] == char:
                    mCnt += 1
                    j+=1
                    break
                j+=1
        if mCnt == len(s):
            return True
        return False
            