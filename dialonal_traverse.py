class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        newArray = []
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                newArray.append(mat[i][j])
        return newArray


if __name__ == "__main__":
    sol = Solution()
    print(sol.findDiagonalOrder([[1,2,3], [4,5,6], [7,8,9]]))