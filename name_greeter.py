name = input("What's your name? ")
names = name.split()
len(names)

if len(names) >= 2:
    print(f"Hello, {names[0]}")