# Python Programming Internship – Task 1
# Submitted by: Gunasekaran L

# 1. Sum of Two Numbers
print("1. Sum of Two Numbers")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum =", num1 + num2)

print("\n----------------------\n")

# 2. Odd or Even Checker
print("2. Odd or Even Checker")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

print("\n----------------------\n")

# 3. Factorial Calculation
print("3. Factorial Calculation")
num = int(input("Enter a number: "))

factorial = 1

if num < 0:
    print("Factorial does not exist for negative numbers")
else:
    for i in range(1, num + 1):
        factorial = factorial * i

    print("Factorial =", factorial)

print("\n----------------------\n")

# 4. Fibonacci Sequence
print("4. Fibonacci Sequence")
n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")

    c = a + b
    a = b
    b = c

print("\n\n----------------------\n")

# 5. String Reverse
print("5. String Reverse")
text = input("Enter a string: ")

reverse_text = text[::-1]

print("Reversed String:", reverse_text)

print("\n----------------------\n")

# 6. Palindrome Check
print("6. Palindrome Check")
word = input("Enter a word: ")

if word == word[::-1]:
    print(word, "is a Palindrome")
else:
    print(word, "is not a Palindrome")

print("\n----------------------\n")

# 7. Leap Year Check
print("7. Leap Year Check")
year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")

print("\n----------------------\n")

# 8. Armstrong Number
print("8. Armstrong Number")
num = int(input("Enter a number: "))

temp = num
sum = 0
digits = len(str(num))

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** digits
    temp = temp // 10

if sum == num:
    print(num, "is an Armstrong Number")
else:
    print(num, "is not an Armstrong Number")