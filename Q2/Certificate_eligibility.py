# Activity Partner: Jeff R. Bausa

day1 = float(input("Give me the total volunteer hours for day 1: "))
day2 = float(input("Give me the total volunteer hours for day 2: "))
day3 = float(input("Give me the total volunteer hours for day 3: "))
quiz_score = int(input("Please input your quiz score: "))
total_hours = day1 + day2 + day3
def calculate_total_hours(day1, day2, day3):
  return total_hours
def get_participation_level(total_hours):
  if total_hours >= 8:
   print("You are Highly Active!")
  elif 5 > total_hours:
   print("Your participation Needs Improvement.")
  else:
   print("You are Active!")
def is_certificate_eligible(total_hours, quiz_score):
 if total_hours >= 8 and 100>= quiz_score >=80:
   print("Certificate Eligibility: True")
 else:
   print("Certificate Eligibility: False")

calculate_total_hours(day1, day2, day3)
get_participation_level(total_hours)
is_certificate_eligible(total_hours, quiz_score)

# Activity Partner: Jeff R. Bausa
