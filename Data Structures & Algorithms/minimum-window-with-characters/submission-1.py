class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tMap = Counter(t)
        sMap = defaultdict(int)
        l = 0
        r = 0
        minL = 0
        minR = 0
        sMap[s[l]] += 1

        while l < len(s) and r < len(s): 
            hasAll = True

            for c in tMap: 
                if sMap[c] < tMap[c]: 
                    hasAll = False
                    break
            
            if not hasAll: 
                if r == len(s) - 1:
                    return s[minL:minR]
                
                r += 1
                sMap[s[r]] += 1

            else: 
                if minR - minL == 0 or r - l + 1 < minR - minL: 
                    minR = r + 1
                    minL = l

                sMap[s[l]] -= 1
                l += 1
        
        return s[minL:minR]