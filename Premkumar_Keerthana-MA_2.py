"""
Questionnaire: For what purposes did you use Generative AI / LLMs when completing your assignment?
[] Not at all
[X] Which ones did you use? (e.g., ChatGPT, Bard, etc.) _____________
[X] Explaining programming concepts
[] Practicing coding exercises
[] Debugging code
[] Reviewing your Python code
[] Optimizing code
[] Writing or completing code
[] Other (please specify): _____________

"""  



"""
Imagine you are developing an interactive python program for managing the students of your class.
Your task is to create a Python program that interacts with the user to collect and analyze data.
The program should perform the following tasks:

  
    1. Create an empty dictionary called student_data. Add Information of 5 current ITECH studdents. Each key will be the student's name. Each value will be another dictionary with "age" and "country".

    2.Collect student information manually. Ask the user to enter information for 2 additional students. For each student: Prompt for name, age, and country. Store the information in student_data using the student’s name as the key.
    Allow the user to skip a student by pressing Enter for the name.
    
    3. Calculate the average age of the students. Create a list of ages manually using the dictionary values. Use sum() and len() to calculate the average. Print the average age.
    
    4. Create a set called students_countries to store unique countries.

    7. Create a list called young_students that includes the names of students who are younger than the average age. Print the list of young students.

    8 .Print out the list of young students and the set of unique countries.
    
    9. 
    Extra Challenges (Optional):
    Calculate and print the total number of students. Calculate and print the percentage of students under the average age.


Deliverables:

Submission on Github
Upload on ILIAS

"""

# 1. Create an empty dictionary
student_data = {}

# Add 5 students manually
student_data["Janna"] = {"age": 24, "country": "Canada"}
student_data["Aylin Kucuk"] = {"age": 27, "country": "Turkey"}
student_data["Felicia"] = {"age": 28, "country": "Germany"}
student_data["Phobe"] = {"age": 23, "country": "Germany"}
student_data["Keerthana"] = {"age": 22, "country": "India"}

# 2. Collect information for 2 more students
print("Enter information for 2 more students (Press Enter to skip):")

for i in range(2):
    name = input("\nEnter student name: ")
    if name == "":
        print("Skipped this student.")
        continue
    age = int(input("Enter age: "))
    country = input("Enter country: ")
    student_data[name] = {"age": age, "country": country}

# 3. Calculate the average age
ages = []
for info in student_data.values():
    ages.append(info["age"])

average_age = sum(ages) / len(ages)
print("\nAverage age of students:", average_age)

# 4. Create a set of unique countries
students_countries = set()
for info in student_data.values():
    students_countries.add(info["country"])

# 5. Create a list of students younger than average age
young_students = []
for name, info in student_data.items():
    if info["age"] < average_age:
        young_students.append(name)

# 6. Print the results
print("\nStudents younger than average age:")
print(young_students)

print("\nUnique countries:")
print(students_countries)

# 7. Extra: Total students and percentage under average age
total_students = len(student_data)
num_young_students = len(young_students)
percentage_under_avg = (num_young_students / total_students) * 100

print("\nTotal number of students:", total_students)
print("Percentage of students under average age:", percentage_under_avg, "%")
