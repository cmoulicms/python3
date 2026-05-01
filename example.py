def main():
    a0 = [0] * 5
    print(a0)
    print(len(a0))

    a1 = [1,2,4, 5,6, 10, 6]

    # copy options
    # In python a1 = a2 only copies the reference (pointer)
    a2= a1.copy() # shallow copy
    a3 = list(a1) # constructor copy
    a4 = a1[:] # slice copy

    

    for i in range(len(a0)):
        print(a0[i])
    print("\n")

    print(list(a0))
if __name__ == "__main__":
    main()