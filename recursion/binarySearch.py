from typing import List


class Solution:
    def binary_search(self, l: int, r: int, nums: List[int], target: int) -> int:
        if l > r:
            return -1
        m = l + (r - l) // 2

        if nums[m] == target:
            return m
        if nums[m] < target:
            return self.binary_search(m + 1, r, nums, target)
        return self.binary_search(l, m - 1, nums, target)

    def search(self, nums: List[int], target: int) -> int:
        return self.binary_search(0, len(nums) - 1, nums, target)


def first_occurance(nums: List[int], target: int) -> int:
    ans = 0

    if l > r:
        return -1
    m = l + (r-1) // 2

    if 

    
if __name__ == "__main__":
    sol = Solution()
    print(sol.search([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15], 7))
    first_occurance([1,2,3,4,5,6,7,7,7,8,9,10,14,15], 7)