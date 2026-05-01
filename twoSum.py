class Solution:
		# time complexity O(N^2)
		# space complexity O(N)
		# brute force solution
		# def twoSum(self, nums: list[int], target: int) -> list[int]:
		# 	n = len(nums)
		# 	for i in range(n):
		# 		for j in range(i+1, n):
		# 			if nums[i] + nums[j] == target:
		# 				return [i, j]

		# hashmap one swap
		def twoSum(self, nums: list[int], target: int) -> list[int]:
			indies = {}
			for i, x in enumerate(nums):
				diff = target - x
				if diff in indies:
					return [indies[diff], i]
				indies[x] = i

if __name__ == "__main__":
	sol = Solution()
	print(sol.twoSum([1,2,3,4,5], 6))