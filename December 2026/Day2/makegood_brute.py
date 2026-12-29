def make_good(self, s):
        while True:
            for i in range(len(s)-1):
                if abs(ord(s[i])-ord(s[i+1]))==32:
                    s=s[:i]+s[i+2:]
                    break
            else:
                return s