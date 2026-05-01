from typing import List


class Solution:
    def maxAreaBruteForce(self, height: List[int]) -> int:
        res = 0

        for i in range(len(height)):
            for j in range(i+1,len(height)):
                res = max(min(height[i],height[j]) * (j-i), res)
        return res
    
    def maxArea(self, height: List[int]) -> int:
        res = 0
        left, right = 0, len(height) -1
        while left < right:
            area = min(height[left], height[right]) * (right-left)
            res = max(res, area)
            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1

        return res


if __name__ == "__main__":
    sol = Solution()
    # print(sol.maxAreaBruteForce([1,8,6,2,5,4,8,3,7]))
    print(sol.maxArea([3,4,5,7,9]))