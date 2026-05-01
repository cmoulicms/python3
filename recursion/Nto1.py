def fun(n: int):
    if n == 0:
        return
    
    print(n)
    fun(n-1)

def funRev(n: int):
    if n == 0:
        return

    fun(n-1)
    print(n)

if __name__ == "__main__":
    fun(5)
