def print1toN(n: int):
    if n == 5:
        print(n)
        return 
    print(n)
    print1toN(n+1)
    


if __name__ == "__main__":
    print1toN(1)
