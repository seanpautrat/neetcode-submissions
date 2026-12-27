class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        l = 0
        hsh = {}
        for i in range(len(s1)):
            hsh[s1[i]] = 1 + hsh.get(s1[i], 0)
        
        for r in range(len(s1) - 1, len(s2)):
            temp = hsh.copy()
            for x in range(l, r + 1):
                if s2[x] in temp:
                    temp[s2[x]] -= 1
                else:
                    break
            else:
                if all(v == 0 for v in temp.values()):
                    return True
            l += 1
            
        return False