# Programming exercise 2, Activity 1
school_items = ["Notebook", "Pen", "Calculator", "Laptop", "Book"]
print("My School Bag:")
print("Item 1: ", school_items[0])
print("Item 2: ", school_items[1])
print("Item 3: ", school_items[2])
print("Item 4: ", school_items[3])
print("Item 5: ", school_items[4])
print("First item: ", school_items[0])
print("Last item: ", school_items[4])
# What I did first was create a list containing all the school supplies, and I named the list school_items. Then, since loops are not allowed, I individually printed them all then used their corresponding index. I knew their indexes because it always starts with 0 and ends with size - 1. Then I printed the First and Last items on the list i made.

# Programming exercise 2, Activity 2
destinations = ["Cebu", "Manila", "Davao", "Baguio", "Palawan"]
print("Destinations:")
for destination in destinations:
    print(destination)
print("Destinations from index 1 to 3:")
print(destinations[1:4])
search_des = str(input("Give me a destination or place to search for: "))
if search_des in destinations:
    print(search_des, "is on the list.")
else:
    print(search_des, "is not on the list.")
destinations[2] = "Iloilo"
print("New Travel Destinations:")
for destination in destinations:
    print(destination)
# What I did first was make the list and named it destinations. Then I put the places on the list then displayed the things on the list using a for loop. Then i printed destination from 1ndex 1 to 3 because the instructions told me to, but i used [1:4] because 4 if excluded. And then I asked the user for a place to check if the user's chosen place is on the list. then I replaced the item on the list in index two, in this case, the third item/Davao with iloilo and then i redisplayed the list with the updated places.
