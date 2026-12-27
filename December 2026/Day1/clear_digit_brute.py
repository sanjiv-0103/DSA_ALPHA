class Solution(object):
    def clearDigits(self, s):
        while True:
            for i in range(len(s)):
                if s[i].isdigit():
                    s=s[:i-1]+s[i+1:]
                    break
            else:
                return s