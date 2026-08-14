#1st bug had a missing speech mark!
print("Welcome to the Bug Hunt!")
name = input("What is your name? ")
# 2nd bug had a concatenation error. fixed with the f-string!
print(f"Nice to meet you, {name}")
age = int(input("How old are you? "))
#3rd bug had same issues as 2nd bug and since it required a digit value for age i converted to int
print(f"Next year you will be {age + 1}")