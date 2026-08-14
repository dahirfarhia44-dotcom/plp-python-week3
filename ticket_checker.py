name = input("Whats your name: ")
age = int(input("How old are you: "))
is_adult = age >= 18
if is_adult:
    print(f"Hello {name}, You are an adult!")
else:
    print(f"Hello {name}, You are not an adult yet!")