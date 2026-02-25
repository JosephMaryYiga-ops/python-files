#if statements
age = int(input("what is your age?"))
if age <=20:
    print("you are young")
elif age <=25:
    print("you are old")
elif age <=30:
    print("you are young")
else:
    print("enter age less than 20")
response = input("do you like some food (yes or no)")
#using boolean
if response == "yes":
    print("you are greedy")
else:
    print("you just saved me")
for_sale = True
if for_sale:
    print("congs you can get it")
else:
    print("fuck off")

print("bye")
#modulus
m = 4
r = m % 2
if r == 0:
    print("even")
