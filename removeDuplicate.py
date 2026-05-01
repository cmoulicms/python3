from typing import List


class Solution:
    def removeDuplicateNotSorted(self, nums: List[int]) -> int:

        noDuplicateMap = {}
        write = 0

        for read in range(len(nums)):
            if nums[read] not in noDuplicateMap:
                noDuplicateMap[nums[read]] = 1
                nums[write] = nums[read]

                write += 1
        return write

    def removeDuplicate(self, nums: List[int]) -> int:
        if not nums:
            return 0
        write = 1

        for read in range(1,len(nums)):
            if nums[read] != nums[write -1]:
                nums[write] = nums[read]

                write += 1
        return write

if __name__ == "__main__":
    sol = Solution()
    # print(sol.removeDuplicateNotSorted([0,0,1,1,1,0,2,3,5,5,9,1,9]))
    print(sol.removeDuplicate([0,0,1,1,1,2,2,2,2,3,4,4,5,5,]))