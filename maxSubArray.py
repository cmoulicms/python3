from typing import List


class Solution:
    def maxSubArray(self, numbers: List[int]) -> int:
        maxSum = 0
        if len(numbers) == 1:
            return numbers[0]
        for i in range(len(numbers)):
            maxSum = numbers[i]
            for j in range(i, len(numbers)):
                if maxSum < maxSum + numbers[j]:
                    maxSum +=numbers[j]
        return maxSum

if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSubArray([-1,-1,-1]))