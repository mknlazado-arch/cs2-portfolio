score1 = float(input("Please give me the first score: "))
score2 = float(input("Please give me the second score: "))
score3 = float(input("Please give me the third score: "))
completed_tasks = int(input("How many tasks have you completed: "))
total = score1 + score2 + score3
average = total / 3
def calculate_average(score1, score2, score3):
  print("The 1st score is", score1, ", the 2nd score is", score2, ", the 3rd score is", score3)
def get_performance(average):
  if 85 > average >= 70:
   print("developing.")
  elif average >= 85:
   print("Mastery.")
  else:
   print("Needs review.")
def is_eligible(average, completed_tasks):
 if completed_tasks >= 3:
  print("Is eligible for challenge: true")
 else:
  print("Is eligible for challenge false")

calculate_average(score1, score2, score3)
get_performance(average)
print("you completed", completed_tasks, "task/s")
is_eligible(average, completed_tasks)

#1. Which function returns a number, which returns a string, and which returns a Boolean?
# calculate_average returns a number, is_eligible is boolean
#2. Explain how the average moves from calculate_average() into get_performance().
#The program gets the total then gets the average
#3. What happens when a student has a high average but has completed fewer than three tasks?
# they have a high average but is not eligible to do challenges.
#4. Why is return more appropriate than simply printing the result inside each function?
# because it helps the code be more cleaner.
