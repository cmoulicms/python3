class Solution:
    def isValid(self, s: str) -> bool:
        i, j = 0, len(s) -1
        while i < j:
            print(s[i] == s[j],i,j,s[i],s[j])
            if s[i] != s[j]:
                return False
        return True
    
if __name__ == "__main__":
    sol = Solution()
    print(sol.isValid("[{()}]"))