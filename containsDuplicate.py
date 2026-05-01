from typing import List


class Solution:
    def containsDuplicate(self, numbers: List[int]):

        print(set(numbers))

if __name__ == "__main__":
    sol = Solution()
    print(sol.containsDuplicate([1,2,3,5,5]))