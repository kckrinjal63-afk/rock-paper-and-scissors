
'''
print ("first class is 101")
#integers
a = 21
print(a)
a=3.13
print(a)


#string
a = "this is a string"
print(a)



#complex
a = 1 + 2j          
print(a)    
name = "Krinjal"
college= "TCMIT"


age = 20
print(name)
print(age)  
print('My name is ',name,'my age is ',age)
print('I am studying in ',college)
a = "string 1"
b = "string 2"
c = a + b
c = 'my name is ' + name + 'my age is ' + str(age)
print(c)    

inpt = input("Enter your name: ")
print (inpt)

num1 =int(input ('enter number 1'))
num2 =int(input ('enter number 2'))

add = num1 + num2
print (add) 


name1 = 'some name'
name2 = 'name1'
name3 = 'name1'

'''

#list

'''
list_1 = [1, 2, 3, 4, 1.1, 2.2, 3.3, 'string1', 'string2', 'string3', "krinsjal"    ]
print(list_1)



item_1 = 123
item_2 = 666
item_3 = 'value3'
item_4 = 'value item'
list_2 = [item_1, item_2, item_3, item_4]
print(list_2)


student = ['krinjal', 4, 3.5, 'TCMIT', 'D']
print (student [0] , student[-1])
print(len(student))
student.append('1')
student.append('texas')
print(student)
'''
'''
name = str(input(' enter name '))
roll = int(input(' enter roll number '))
grade = float( input(' enter grade ')) 
section = str(input(' enter section '))

#dictonary
student= {
    'name': name,
    'roll': roll,
    'grade': grade,
    'section': section
}
print(student['grade'])
print(student['name'])

student ['section'] = 'A'  


college ={
       'name' : texas,
       'location':mitrapark,
       'esatabilished': 2001,
       'Total students': 200,
    'Courses': ['BIT', 'MIT', 'BBA', 'MBA']
}

print(college['Courses'])
print(college['esatabilished'])
'''


#loop 
list =[1, 2, 3, 4, 5]
'''
for item in lst : 
    print (item)

for i in range(5):
    print(i)    



for i in range (3 , 10 ):
    print (i)

for i in range (1, 10, 2):
    print(i)
    
for  i in range (2, 10):
    print (f"{i} is even number")



for i in range (1, 10 ):
    print(f"{i} is odd number")

'''


for i in [0, 4, 2]:
    print(i)


for i in range ( len(list)):
    print(list[i])






























