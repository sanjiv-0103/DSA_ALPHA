class Solution(object):
    def finalString(self, s):
        """
        :type s: str
        :rtype: str
        """
        res=""
        for c in s:
            if c=="i":
                res=res[::-1]
            else:
                res+=c
        return res