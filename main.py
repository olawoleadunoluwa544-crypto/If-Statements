number =int(input("enter a number: "))
even=[0,2,4,6,8]

if number % 10 in even:
    print(f"{number} is even")
else:
    print(f"{number} is odd")