class Solution:
    def dominateIndex(self, nums: list[int]) -> int:
        largest = -1
        secondLargest = -1
        maxIndex = 0

        for i,item in enumerate(nums):
            if item > largest:
                secondLargest = largest
                largest = item
                maxIndex = i
            elif item > secondLargest:
                secondLargest = item
        if largest >= 2*secondLargest:
            return maxIndex
        return -1
        
if __name__ == "__main__":
    sol = Solution()
    print(sol.dominateIndex([3,6,1,0]))