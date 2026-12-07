class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars_s = {}
        chars_t = {}
        for i in range(len(s)):
            if s[i] in chars_s:
                chars_s[s[i]] += 1
            else: 
                chars_s[s[i]] = 1

        for i in range(len(t)):
            if t[i] in chars_t:
                chars_t[t[i]] += 1
            else: 
                chars_t[t[i]] = 1
        
        return chars_s == chars_t