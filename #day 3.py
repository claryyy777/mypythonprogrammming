#day 3

def second_largest(arr):
    if len(arr) < 2:
        return -1

    largest = second = -1

    for num in arr:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num

    return second if second != -1 else -1


# Example
arr = [12, 35, 1, 10, 34, 1]
print(second_largest(arr))   # Output: 34




#
def longest_word(words):
    longest = max(words, key=len)
    return longest, len(longest)

# Example
words = ["apple", "banana", "strawberry", "kiwi"]
word, length = longest_word(words)
print("Longest word:", word)
print("Length:", length)






#
text = "Apple,Banana,Orange,Grapes"

entries = text.split(",")

print(entries)




$raw_data = "  mAtThEw , sArAh,   bOb, jEnNiFeR ,AlIcE  "

# i. Remove whitespace
raw_data = raw_data.strip()

# ii. Split into a list
names = raw_data.split(",")

# iii. Clean each item
names = [name.strip().title() for name in names]

# iv. Remove "Bob" if it exists
if "Bob" in names:
    names.remove("Bob")

# v. Add "Charlie"
names.append("Charlie")

# vi. Sort alphabetically
names.sort()

# vii. Find the index of "Jennifer"
index = names.index("Jennifer")

print("Final List:", names)
print("Index of Jennifer:", index)
