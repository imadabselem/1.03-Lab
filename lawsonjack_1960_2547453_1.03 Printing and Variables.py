# ascii man

print('''          * 
     *       *
  *            *
  *            *
    *        *
        *
*       *
  *     *
    * * * * * *    Hi, nice to meet you!
         *
         *
         *
         *
         *
      *     *
   *          *
''')

# printing
print("1")
print(1)
print(1+2)
print(5+9)
print("1"+"2")
print("ha"*3+"!")
print("this"+" "+"is"+" "+"a"+" "+"sentence"+".")

# printing - 2
# it says to print(“6” + 2) but that wont get the answer you want so..
print("6"*2)
# the rest of the prints in this section will be in the correct format with no farther explanation
print("6" + " 2")
print(6+2)
# the next one is already in correct format
print("6"+"2")

# Variables and casting
animal = "dogs"
print(animal+" are really cool.")
# print(dogs+" are really cool") name not defined fix by putting quote around dogs
age = 5
# print("onyx is "+age) age is flagged as an int, define as a str to fix
print("onyx is "+str(age))

# Lucky number
favoritenumber = 578 
birthdaymonth = 5
luckynumber = favoritenumber+birthdaymonth
print("Your lucky number is "+str(luckynumber)+"!")
# you can also do this with the input function
# favorite=input("whats your favorite number?")
# birthday=input("what month were you born?")
# lucky=int(favorite)+int(birthday)
# print("your lucky number is "+str(lucky)+"!")
# now it is correct for all who run the code because it asks questions instead of defined answers

# printing shortcuts
print("***This is method 1 using 4 print statements (including the line)")
print("Twinkle Twinkle")
print("  Little star")
print("    How I wonder what you are")
print("***This is method 2: Using 2 print statements (including this line) and triple quotes")
print("""Twinkle Twinkle
  Little star
    How I wonder what you are""")
print("***This is method 3: Using only one print command (including this line) that is not triple quotes\nTwinkle Twinkle\n  Little star\n    How I wonder what you are")