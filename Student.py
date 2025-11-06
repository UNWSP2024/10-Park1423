##
# --Student Marks--
# By Parker Jolly
# Description: Takes a students marks and name and checks if they passed or failed
# Notes: Wasnt sure which small programs were met, so I did this one:
# https://www.youtube.com/watch?v=pnWINBJ3-yA&list=PL98qAXLA6afuh50qD2MdAj3ofYjZR_Phn&index=21 at 13:03
##


class Student:
    def check_pass_fail(self):
        if self.marks >= 40:
            return True
        else:
            return False
        
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

student1 = Student("Harry Potter", 85)
student2 = Student("Janet", 30)
did_pass = student1.check_pass_fail()
print(did_pass)
did_pass = student2.check_pass_fail()
print(did_pass)