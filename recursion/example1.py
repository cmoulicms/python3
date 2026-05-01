def modify_data(num, arr):
    num = num + 10       # Attempting to change the integer
    arr.append(4)        # Attempting to change the list
    return num           # Passing a value back

def main():
    x = 5
    my_list = [1, 2, 3]
    
    new_x = modify_data(x, my_list)
    
    print("x is:", x)
    print("new_x is:", new_x)
    print("my_list is:", my_list)

if __name__ == "__main__":
    main()