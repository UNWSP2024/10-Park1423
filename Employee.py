##
# --Employee Class--
# By Parker Jolly
# Description: A class to store some data about employees.
# Notes: Wasnt sure if that was the format wanted in the __str__ function but thats what I gave
##

class Employee():

    def __init__(self, name, ID_number, department, job_title):
        # Declare variables
        self.name = name
        self.id = ID_number
        self.department = department
        self.job = job_title

    def __str__(self):
        # Return formatted variables. The id is converted to a string so it aligns to the right insead of the left.
        return f"{self.name:15} {str(self.id):12} {self.department:15} {self.job:20}"
    
# Create employees
employee1 = Employee("Susan Meyers", 47899, "Accounting", "Vice President")
employee2 = Employee("Mark Jones", 39119, "IT", "Programmer")
employee3 = Employee("Joy Rogers", 81774, "Manufacturing", "Engineer")

# Print data
print("NAME            ID NUMBER    DEPARTMENT      JOB TITLE")
print(employee1)
print(employee2)
print(employee3)