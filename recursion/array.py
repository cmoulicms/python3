from typing import List

def printArray(nums: List[int], index):
    if index == len(nums) - 1:
        print(nums[index])
        return 
    print(nums[index])
    printArray(nums, index + 1)

def reverseArray(nums: List[int]) -> List[int]:
    if len(nums) == -1:
        return
    nums.pop()
    return reverseArray(nums[:1]) + nums[-1]


if __name__ == "__main__":
    printArray([1,2,3,4,5,6],0)