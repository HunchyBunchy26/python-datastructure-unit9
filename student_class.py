#student1 = {"name": "Natalie", "course": "Web Dev"}
#student2 = {"name": "Mary", "course": "Art"}
#student3 = {"name": "John", "course": "Music"}

#print(f"My name is {student1.get("name")} and I'm studying {student1.get("course")}")

#print(f"My name is {student2.get("name")} and I'm studying {student2.get("course")}")

#print(f"My name is {student3.get("name")} and I'm studying {student3.get("course")}")


#better code than above
#def introduce(student):
    #print(f"My name is {student.get("name")} and I'm studying {student.get("course")}")
    
#introduce(student1)
#introduce(student2)
#introduce(student3)

#-----------------------------------------------------------------------------------------
#CLEANER VERSION OF ABOVE#
#THIS IS LIKE A TEMPLATE OF A STUDENT AND A COURSE
class Student:
    def __init__ (self, name, course):
        self.name = name
        self.course = course
        
    #BEHAVIOUR - ANY Student introduces himself
    #def introduce(self, year):
    def introduce(self):
        print(f"My name is {self.name} and I'm studying {self.course}")
     
    #THIS IS TO PASS A YEAR AT THE END OF THE SENTENCE   
    #def enrol_year(self, year):
        #self.introduce(year)
        
#HOW TO CREATE AN INSTANCE/OBJECT THAT IS DEFINED BY THE CLASS ABOVE (Student) 
#student1 = Student("Natalie", "Web Dev")
#student2 = Student("Mary", "Art")
#student3 = Student("John", "Music")
#student4 = Student("Jane", "Engineer")

# BECAUSE THERE COULD BE HUNDREDS OF STUDENTS - CANT LIST THEM ALL THEREFORE USE VARIABLE WITH SQUARE LIST BRACKETS
# NO NEED TO LIST EACH STUDENT BUT USE THE CLASS TO DEFINE LIST
students = [
    Student("Natalie", "Web Dev"),
    Student("Mary", "Art"),
    Student("John", "Music"),
    Student("Jane", "Engineer")
]

# THIS IS NOW TO LOOP INSIDE THE DATA - THIS WILL SAVE IN THOUSANDS OF LINES
for students in students:
    students.introduce()

#THIS FOR QUERYING SPECIFIC STUDENTS ON A COURSE    
#for students in students:
    #if ("Dev" in students.course):
        #students.introduce()
        
#dev_students = [student for student in students if "Dev" in student.course]

#print(dev_students)

#student1.introduce()
#student2.introduce()
#student3.introduce()

#student1.enrol_year(2)
#student2.enrol_year(1)
#student3.enrol_year(3)
#student4.enrol_year(5)