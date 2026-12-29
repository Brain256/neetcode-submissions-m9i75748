class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tMap = Counter(t)
        sMap = defaultdict(int)
        l = 0
        r = 0
        minL = 0
        minR = 0
        have = 0

        sMap[s[l]] += 1

        if sMap[s[l]] == tMap[s[l]]: 
            have += 1

        while l < len(s) and r < len(s): 

            if have != len(tMap): 
                if r == len(s) - 1:
                    return s[minL:minR]
                
                r += 1
                sMap[s[r]] += 1
                if sMap[s[r]] == tMap[s[r]]: 
                    have += 1

            else: 
                if minR - minL == 0 or r - l + 1 < minR - minL: 
                    minR = r + 1
                    minL = l

                sMap[s[l]] -= 1

                if sMap[s[l]] < tMap[s[l]]: 
                    have -= 1

                l += 1

        return s[minL:minR]