def printCharInString(s: str):

    if s == "":
        return
    else:
        print(s[0])
        printCharInString(s[1:])

def printCharInReverse(s: str): 
    if s == "":
        return 
    
    else:
        printCharInReverse(s[1:])
        print(s[0])

def countChar(s: str) -> int:
    if len(s) == 0:
        return 0
    if len(s) == 1:
        return 1

    return 1 + countChar(s[1:])

# remove 'a' from given string


# reverse a string
def reverseString(s: str) -> str:
    if s == "":
        return ""

    return reverseString(s[1:]) + s[0]

def sumOfDigits(s: str) -> int:
    if len(s) == 0:
        return 0
    if len(s) == 1:
        return int(s[0])
    
    return int(s[0]) + sumOfDigits(s[1:])

if __name__ == "__main__":
    # printCharInString("chan")
    # printCharInReverse("srini")
    # print(reverseString("mouli"))
    # print(countChar("chan"))
    print(sumOfDigits("9583"))