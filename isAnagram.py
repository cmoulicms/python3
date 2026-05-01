class Solution:
    def isAnagramSorted(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        return sorted(s) == sorted(t)
    
    def isAnagramHashMap(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        countS, countT = {}, {}

        for i in range(len(s)):
            if s[i] in countS:
                countS[s[i]] += 1
            else:
                countS[s[i]] = 1
        
        for i in range(len(t)):
            if t[i] in countT:
                countT[t[i]] +=1
            else:
                countT[t[i]] = 1
        return countS == countT
            

            

if __name__ == "__main__":
    sol = Solution()
    # print(sol.isAnagramSorted("chandra", "drachan"))
    print(sol.isAnagramHashMap("chandramouli", "drachaniluom"))