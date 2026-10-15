price = float(input("Please give me the price of the item: "))
quantity = int(input("Please enter the quantity: "))
payment = int(input("Please give me the payment: "))
total = price * quantity
change = payment - total
def calculate_total(price, quantity):
  print("The price is", price,"," "the quantity is", quantity,"," "so the total is", total)
def calculate_change(payment, total):
  if total > payment:
   print("Payment not enough, please give me the remaining", abs(change), "needed.")
  else:
   print("Your payment is", payment,"," "your total is", total,"," "so your change is", change)
calculate_total(price, quantity)
calculate_change(payment, total)
#QUESTIONS
# It helps in helping organize the code and helps us do things we cannot do without functions
# The parameters depend on what is entered in the argument
# It is stored in the variable "total" and is later used to calculate the change
# So the code is more organized
