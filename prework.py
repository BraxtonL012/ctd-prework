# This script asks for the user's name and age, then greets them
# and tells them whether they can vote based on their age.

name = input("what is your name? ")
age = int(input("How old are you?"))

print("Hello, " + name + " ! You are " + str(age) + " years old.")

if age > 18:
    print("You are old enough to vote!")
elif age > 16:
    print("You can vote in just a few years!")
else:
    print("You are not old enough to vote yet.")
      
