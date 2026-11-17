#Exercise 1: Count Even Numbers
#To use an in range loop, you must have a starting point, an ending point, and the increment or decrement. I used 2 as the starting point, 21 as the ending point excluding 21, and 2 as the increment.
for number in range(2, 21, 2):
    print(number)

#Exercise 2: The Countdown Timer
#To do a while loop, you must have a condition set so that when the while loop meets the condition, the loop stops. First, we must set the starting number of the countdown, which is 10. Then we must set the condition that we must subract from the number by the default decrement, which is 1 until it is equal to 1 then print "Time is up!"
number = 10
while number >= 1:
    print(number)
    number -= 1
print("Time is up!")

#Exercise 3: Skip Multiples
# First, we need to set a starting point and an ending point, the we will use % 3 == 0 to see if a number is divisible by 3 without any remainder, then wi will use continue to skip the numbers that are divisible by 3 without any remainder then we display the numbers that are not or has remainders when divided by 3.
for number in range(1, 16):
  if number % 3 == 0:
        continue
  print(number)

#Exercise 4. Multiplication Table Generator
#First we will make a function, we will ask the user for a number then we will multiply it i by. i's value is 1-10 so the number will be multiplied by 1-10. then we will call the function
number = int(input("Enter a number: "))
def show_table(number):
    for i in range(1, 11):
        product = number * i
        print(number, "x", i, "=", product)
show_table(number)
