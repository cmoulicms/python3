from typing import List

class Solution:
    def twoSumBruteForce(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            for j in range(i+1, len(numbers)):
                if numbers[i] + numbers[j] == target:
                    return [i+1, j+1]

        return []
    
    def twoSumTwoPointers(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) -1

        while left < right:
            curSum = numbers[left] + numbers[right]

            if curSum > target:
                right -= 1
            
            elif curSum < target:
                left += 1
            else:
                return [left+1, right+1]
                
        return []

    
if __name__ == "__main__":
    sol = Solution()
    # print(sol.twoSumBruteForce([1,2,3,4],3))
    print(sol.twoSumTwoPointers([1,2,3,4,5,6],5))
