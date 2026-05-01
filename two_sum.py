from typing import List


class Solution:
    def twoSumHashMap(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return []

    def twoSumTwoPointers(self, nums: List[int], target: int) -> List[int]:
        left, right = 0, len(nums) -1
        
        while left < right:
            sum = nums[left] + nums[right]
            if sum == target:
                return [left, right]
            elif sum > target:
                right -=1
            else:
                left +=1
            
        return []
            
    
if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSumTwoPointers([1,2,4,5], 6))
    