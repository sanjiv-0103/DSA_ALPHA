from collections import deque

class Solution(object):
    def finalString(self, s):
        """
        :type s: str
        :rtype: str
        """
        dq=deque()
        rev=False
        for c in s:
            if c=="i":
                rev=not rev
            elif rev:
                dq.appendleft(c)
            else:
                dq.append(c)
        return "".join(reversed(dq) if rev else dq)