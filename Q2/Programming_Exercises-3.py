# Programming Exercise 3
# Problem 1
print("Science Club Supply Organizer")
supplies = ["Glue", "Scissors", "Paper"]
print("Original supplies:")
print(supplies)
supplies.append("Tape")
print("After adding tape:")
print(supplies)
supplies.insert(1, "Markers")
print("After inserting markers:")
print(supplies)
supplies.remove("Glue")
print("After removing glue:")
print(supplies)
print("Total Supplies:", len(supplies))
#I used the "Expected Output" as my outline for this output. First i displayed "Science Club Supply Organizer" just like in the guidelines. 
#I made the list containing the supplies then i used .append to add a thing at the end of my list, used .insert to add something to a specific index in the list, 
#and .remove to remove somthing on the list. after that, i redisplayed the updated list

# Problem 2
print("Classroom Attendance Counter")
attendance = ["Present", "Absent", "Present","Present", "Absent", "Present"]
for i in range(len(attendance)):
    print("Student", i + 1, ":", attendance[i])
present_count = attendance.count("Present")
absent_count = attendance.count("Absent")
total_students = len(attendance)
print("Attendance summary")
print("Present:", present_count)
print("Absent:", absent_count)
print("Total Students:", total_students)
# I used the expected output as my guide. First, I copied the expected output and made my original code that satisfied all the requirements.
