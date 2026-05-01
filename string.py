from collections import defaultdict

class Solution:
    def sortString(self, s: str):
        res = defaultdict(list)
        res[0].append(1)
        print(res)
    
if __name__ == "__main__":
    sol = Solution()
    print(sol.sortString("abdogoyt"))