class Solution:
    def findPivotIndex(self, nums: list[int]) -> int:
        S = sum(nums)
        leftSum = 0
        for i, x in enumerate(nums):
            if leftSum == (S - leftSum -x ):
                return i
            leftSum += x
        return -1

if __name__ == "__main__":
    sol = Solution()
    print(sol.findPivotIndex([1,7,3,6,5,6]))