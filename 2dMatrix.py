from typing import List

def traverse(matrix: List[List[int]]):
    print(len(matrix))
    print(len(matrix[0]))
    print(matrix[1][-1])

if __name__ == "__main__":
    traverse([[1,2,3,4], [5,6,7,8], [9,10,11,12]])