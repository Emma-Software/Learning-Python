# From Coddy.tech

print("Welcome to FizzBuzz!")

def fizzbuzz(inp):
    if inp % 3 == 0 and inp % 7 == 0:
        return "FizzBuzz"
    elif inp % 3 == 0:
        return "Fizz"
    elif inp % 7 == 0:
        return "Buzz"
    else:
        if "3" in str(inp):
            return "Almost Fizz"
        return inp 

n = int(input("Enter a number: "))
for i in range(1, n + 1):
    result = fizzbuzz(i)
    print(result)     