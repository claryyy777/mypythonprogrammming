numbers = range(1, 21)

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print(even_numbers)





#
result = ["even" if x % 2 == 0 else "odd" for x in range(1, 6)]

print(result)




#
sentence = "hello world"

consonants = [ch for ch in sentence if ch.isalpha() and ch.lower() not in "aeiou"]

print(consonants)




#
def pascal_triangle(n):
    for i in range(n):
        row = [1]

        if i > 0:
            for j in range(1, i):
                row.append(prev_row[j - 1] + prev_row[j])
            row.append(1)

        print(row)
        prev_row = row

# Example
pascal_triangle(5)





#
def power(base, exponent=2):
    return base ** exponent

# Example
print(power(3, exponent=4))
print(power(5))






#
def greet(name, greeting="Welcome"):
    return f"{greeting}, {name}!"

# Example
print(greet("Matthew"))
print(greet("Sarah", greeting="Good Morning"))





#
def billing_calculator(*prices, **charges):
    total_prices = sum(prices)
    total_deductions = sum(charges.values())
    return total_prices - total_deductions

# Example
total = billing_calculator(
    100, 250, 50,
    discount=30,
    coupon=20,
    service_fee=10
)

print("Final Bill:", total)