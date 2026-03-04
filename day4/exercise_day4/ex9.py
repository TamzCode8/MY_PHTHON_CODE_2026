# 3 AND 5 DIVISION CALC
number =int(input("enter a number"))

if number %15 == 0:
    print("FizzBuzz")
elif number %5 == 0:
    print("Buzz")
elif number %3 == 0:
    print("Fizz")
else:
    print("NOT DIVISIBLE")
