def print1(n: int):
    if n == 5:
        return 
    print(n)
    print1(n+1)

if __name__ == "__main__":
    print1(1)