def power(x: int, n: int) -> int:
    if n == 1:
        return x
    return x * power(x, n-1)

if __name__ == "__main__":
    print(power(2,4))