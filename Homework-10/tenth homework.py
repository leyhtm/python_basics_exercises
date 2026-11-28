class Student:
    def __init__(self,name,student_num,grades_list):
        self.name=name
        self.student_num=student_num
        self.grades_list=grades_list
    def add_grade(self,grade):
        if 0<=grade<=100:
            self.grades_list.append(grade)
        else:
            print("invalid grade")
    def get_average(self):
        try:
            average=sum(self.grades_list)/len(self.grades_list)
            return average
        except:
            print("len of the list is 0")
    def is_passed(self): #if each grade is more than 60
        for grade in self.grades_list:
            if grade <= 60:
                print("FAILED")
                break
        else:
            print("Passed")


student1= Student("Leila",12345,[80,90,67,75])
student1.add_grade(90)
print(student1.get_average())
student1.is_passed()

student2= Student("Sherko",44210,[80,97,40,68])
print(student2.get_average())
student2.is_passed()