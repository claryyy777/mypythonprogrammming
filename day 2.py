def calculate(num1, num2):
    product = num1 * num2
    if product <= 1000:
        return product
    else:
        return num1 + num2

# Example
print(calculate(20, 30))
print(calculate(40, 30))


previous_num = 0

for current_num in range(10):
    total = previous_num + current_num
    print("Current Number:", current_num,
          "Previous Number:", previous_num,
          "Sum:", total)
    previous_num = current_num




    numbers = [10, 15, 23, 40, 55, 62, 75, 81]

print("Numbers divisible by 5:")
for num in numbers:
    if num % 5 == 0:
        print(num)







num = int(input("Enter a number: "))

factorial = 1

for i in range(1, num + 1):
    factorial *= i

print("Factorial of", num, "is", factorial)




fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

fruits.append("Pineapple")
fruits.pop(1)

print(fruits)








sentence = input("Enter a sentence: ")

count = 0

for char in sentence.lower():
    if char in "aeiou":
        count += 1

print("Total vowels:", count)







numbers = [45, 12, 89, 34, 2, 67, 99, 10]

largest = max(numbers)
smallest = min(numbers)

print("Largest number:", largest)
print("Smallest number:", smallest)






for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()






    for i in range(5, 0, -1):
    for j in range(i, 0, -1):
        print(j, end=" ")
    print()