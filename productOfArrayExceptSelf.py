from typing import List

class Solution:
    def productExceptSelfBruteForce(self,nums: List[int]) -> List[int]:
        n = len(nums)
        output = [0] * n
        for i in range(len(nums)):
            prod = 1
            for j in range(len(nums)):
                if i != j:
                    prod *= nums[j]
            output[i] = prod
            
        return output
    
if __name__ == "__main__":
    sol = Solution()
    print(sol.productExceptSelfBruteForce([1,2,3,4]))