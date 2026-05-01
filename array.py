class Solution:
    def example(self, ransomNote: str,magazine: str):
        for i in ransomNote:
            if i in magazine:
                magazine = magazine.replace(i, "", 1)
            else:
                return False
        return True

if __name__ == "__main__":
    sol = Solution()
    print(sol.example("chandramouli", "moulichandramouli"))