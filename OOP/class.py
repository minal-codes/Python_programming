class Employee:
    language = "Py" #This is a class attribute
    salary = 1200000


Minal = Employee()
Minal.name = "Minal" #This is a instance attribute
print(Minal.name,Minal.language,Minal.salary)

rohan = Employee()
rohan.name = "Rohan "
print(rohan.name,rohan.salary,rohan.language)

#here name is object attribute and salary and salary 
# and language are attribute as they directly belong to the class