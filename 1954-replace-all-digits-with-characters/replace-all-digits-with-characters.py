class Solution:
    def replaceDigits(self, s: str) -> str:
        n=0
        c='a'
        a=""
        for i in range(len(s)):
            if (i%2!=0):
                c=chr(((ord(c)+int(s[i]))-ord('a'))%26+ord('a'))
            else:
                c=s[i]
            a+=c
        return a
            

        