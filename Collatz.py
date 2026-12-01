def isEven(input1):
    if ((input1 % 2) == 0):
        return True
    else:
        return False

def evenCase(input1):
    input1 = input1 / 2
    return int(input1)

def oddCase(input1):
    input1 = (input1 * 3) + 1
    return int(input1)

counter = 0
num1 = int(input("Enter Starting Number: "))

print(f"{counter}. {num1}")

while (num1 > 1):
    if isEven(num1) == True:
        num1 = evenCase(num1)
        counter += 1

        print(f"{counter}. {num1}")
    else:
        num1 = oddCase(num1)
        counter += 1

        print(f"{counter}. {num1}")

